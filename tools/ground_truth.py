"""Build an independent answer key for a Python repository.

CodeZero's documentation says references are "matched by name" and callers are
"heuristic". This script works the same questions out a different way: it reads
the import statements, so it knows WHICH `create_user` a call refers to. Its
answers are what CodeZero's answers are checked against.

It only reads files. It never imports or runs the repository's code.

Usage:
    python tools/ground_truth.py <repo> --source backend routes
    python tools/ground_truth.py <repo> --source backend impact app.crud.create_user
    python tools/ground_truth.py <repo> --source backend names create_user

Known limits: Python only; static only (no getattr, no string lookups); nested
functions count as part of the function that contains them; `import *` and
calls made over HTTP are not followed.
"""

from __future__ import annotations

import argparse
import ast
import re
import sys
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path

HTTP_METHODS = {"get", "post", "put", "patch", "delete"}
# Python 3.14 allows `except A, B:`. Older parsers reject it, so add brackets.
BARE_EXCEPT = re.compile(r"^(\s*except )([^():\n]+,[^():\n]+)(:)", re.MULTILINE)


@dataclass(frozen=True)
class Route:
    method: str
    path: str
    handler: str
    location: str


@dataclass(frozen=True)
class Module:
    name: str
    path: str
    tree: ast.Module


def parse_source(source: str) -> ast.Module:
    return ast.parse(BARE_EXCEPT.sub(r"\1(\2)\3", source))


def load_modules(root: Path, files: list[Path]) -> list[Module]:
    modules = []
    for file in files:
        relative = file.relative_to(root)
        parts = relative.with_suffix("").parts
        name = ".".join(parts[:-1] if parts[-1] == "__init__" else parts)
        tree = parse_source(file.read_text(encoding="utf-8"))
        modules.append(Module(name, relative.as_posix(), tree))
    return modules


def imported_names(tree: ast.Module) -> dict[str, str]:
    """Map each local name to the full name it was imported from."""
    names: dict[str, str] = {}
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom) and node.module and not node.level:
            for alias in node.names:
                names[alias.asname or alias.name] = f"{node.module}.{alias.name}"
        elif isinstance(node, ast.Import):
            for alias in node.names:
                local = alias.asname or alias.name.split(".")[0]
                names[local] = alias.name if alias.asname else local
    return names


def top_level_symbols(tree: ast.Module) -> dict[str, ast.stmt]:
    symbols: dict[str, ast.stmt] = {}
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            symbols[node.name] = node
        elif isinstance(node, (ast.Assign, ast.AnnAssign)):
            targets = node.targets if isinstance(node, ast.Assign) else [node.target]
            for target in targets:
                if isinstance(target, ast.Name):
                    symbols[target.id] = node
    return symbols


def dotted_name(node: ast.AST) -> str | None:
    """Turn the syntax for `a.b.c` back into the text "a.b.c"."""
    parts: list[str] = []
    while isinstance(node, ast.Attribute):
        parts.append(node.attr)
        node = node.value
    if not isinstance(node, ast.Name):
        return None
    return ".".join([node.id, *reversed(parts)])


@dataclass
class SymbolGraph:
    """Who refers to whom, using full names such as `app.crud.create_user`."""

    locations: dict[str, str] = field(default_factory=dict)
    dependents: dict[str, set[str]] = field(default_factory=lambda: defaultdict(set))

    @classmethod
    def build(cls, root: Path, files: list[Path]) -> SymbolGraph:
        graph = cls()
        modules = load_modules(root, files)
        for module in modules:
            for name, node in top_level_symbols(module.tree).items():
                graph.locations[f"{module.name}.{name}"] = f"{module.path}:{node.lineno}"
        for module in modules:
            graph._add_references(module)
        return graph

    def _add_references(self, module: Module) -> None:
        local = {name: f"{module.name}.{name}" for name in top_level_symbols(module.tree)}
        scope = {**imported_names(module.tree), **local}
        for name, symbol in top_level_symbols(module.tree).items():
            owner = f"{module.name}.{name}"
            for node in ast.walk(symbol):
                target = self._resolve(dotted_name(node), scope)
                if target and target != owner:
                    self.dependents[target].add(owner)

    def _resolve(self, dotted: str | None, scope: dict[str, str]) -> str | None:
        if not dotted:
            return None
        head, _, rest = dotted.partition(".")
        if head not in scope:
            return None
        full = f"{scope[head]}.{rest}" if rest else scope[head]
        while full and full not in self.locations:
            full = full.rpartition(".")[0]
        return full or None

    def direct_dependents(self, symbol: str) -> set[str]:
        self._require(symbol)
        return set(self.dependents.get(symbol, set()))

    def impact(self, symbol: str) -> dict[str, int]:
        """Everything that reaches `symbol`, with the number of steps away."""
        self._require(symbol)
        distance: dict[str, int] = {}
        frontier, step = {symbol}, 1
        while frontier:
            reached = set().union(*(self.dependents.get(s, set()) for s in frontier))
            frontier = reached - distance.keys() - {symbol}
            distance.update({name: step for name in frontier})
            step += 1
        return distance

    def _require(self, symbol: str) -> None:
        if symbol not in self.locations:
            raise KeyError(f"{symbol} is not a top-level symbol in the scanned files")


def find_routes(root: Path, files: list[Path]) -> list[Route]:
    routes = []
    for module in load_modules(root, files):
        symbols = top_level_symbols(module.tree)
        prefix = router_prefix(symbols.get("router"))
        for name, node in symbols.items():
            for decorator in getattr(node, "decorator_list", []):
                route = read_route(decorator, prefix)
                if route:
                    location = f"{module.path}:{node.lineno}"
                    routes.append(Route(*route, f"{module.name}.{name}", location))
    return routes


def router_prefix(node: ast.stmt | None) -> str:
    call = getattr(node, "value", None)
    for keyword in getattr(call, "keywords", []):
        if keyword.arg == "prefix" and isinstance(keyword.value, ast.Constant):
            return str(keyword.value.value)
    return ""


def read_route(decorator: ast.expr, prefix: str) -> tuple[str, str] | None:
    if not (isinstance(decorator, ast.Call) and decorator.args):
        return None
    owner, _, method = (dotted_name(decorator.func) or "").rpartition(".")
    path = decorator.args[0]
    if owner != "router" or method not in HTTP_METHODS or not isinstance(path, ast.Constant):
        return None
    return method.upper(), prefix + str(path.value)


def name_matches(root: Path, files: list[Path], name: str) -> list[str]:
    """Every line containing the name, which is what matching by name alone sees."""
    pattern = re.compile(rf"\b{re.escape(name)}\b")
    return [
        f"{file.relative_to(root).as_posix()}:{number}"
        for file in files
        for number, line in enumerate(file.read_text(encoding="utf-8").splitlines(), 1)
        if pattern.search(line)
    ]


def main() -> int:
    parser = argparse.ArgumentParser(description="Independent answer key for a repository")
    parser.add_argument("repo", type=Path)
    parser.add_argument("--source", default=".", help="folder imports start from")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("routes")
    commands.add_parser("impact").add_argument("symbol")
    commands.add_parser("names").add_argument("name")
    args = parser.parse_args()

    root = (args.repo / args.source).resolve()
    if not root.is_dir():
        parser.error(f"folder not found: {root}")
    files = sorted(p for p in root.rglob("*.py") if ".venv" not in p.parts)
    if not files:
        parser.error(f"no Python files under {root}")

    if args.command == "routes":
        routes = find_routes(root, files)
        for route in routes:
            print(f"{route.method:6} {route.path:42} {route.handler:48} {route.location}")
        print(f"\n{len(routes)} routes")
    elif args.command == "names":
        hits = name_matches(root, files, args.name)
        print("\n".join(hits), f"\n\n{len(hits)} lines contain the name")
    else:
        graph = SymbolGraph.build(root, files)
        try:
            impact = graph.impact(args.symbol)
        except KeyError as error:
            parser.error(str(error.args[0]))
        for name, step in sorted(impact.items(), key=lambda item: (item[1], item[0])):
            print(f"step {step}  {name:62} {graph.locations[name]}")
        tests = sum(name.startswith("tests.") for name in impact)
        print(f"\n{len(impact)} dependents: {len(impact) - tests} in app code, {tests} in tests")
    return 0


if __name__ == "__main__":
    sys.exit(main())
