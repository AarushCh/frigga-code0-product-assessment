"""Count the file-to-file import links in a repository under different rules.

Used to check the numbers shown in Code0's Graph view (experiment X4). It reads
files only and changes nothing.

    python tools/import_links.py path/to/full-stack-fastapi-template
"""

import argparse
import ast
import posixpath
import re
import subprocess
from pathlib import Path

CODE_FILE = re.compile(r"\.(py|tsx?|jsx?|mjs)$")
TEST_FILE = re.compile(r"(^|/)tests?/|\.(spec|test)\.")
TS_IMPORT = re.compile(r"""(?:from|import)\s*\(?\s*["']([^"']+)["']""")
# Python 3.14 allows "except A, B:". Older parsers need the brackets.
BARE_EXCEPT = re.compile(r"except (\w+(?:, \w+)+):")
TS_ENDINGS = ("", ".ts", ".tsx", "/index.ts", "/index.tsx")


def python_links(source, files, root="backend", follow_submodules=True):
    """Files imported by Python source. Without follow_submodules, "from app
    import crud" counts as a link to app/__init__.py instead of app/crud.py."""

    def find(module):
        path = f"{root}/{module.replace('.', '/')}"
        return next((c for c in (f"{path}.py", f"{path}/__init__.py") if c in files), None)

    links = set()
    for node in ast.walk(ast.parse(BARE_EXCEPT.sub(r"except (\1):", source))):
        if isinstance(node, ast.Import):
            links.update(find(alias.name) for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module and not node.level:
            for alias in node.names:
                submodule = find(f"{node.module}.{alias.name}") if follow_submodules else None
                links.add(submodule or find(node.module))
    return links - {None}


def typescript_links(source, path, files, alias_root="frontend/src", follow_alias=True):
    """Files imported by TypeScript source. "@/" is the shortcut that this
    repository defines in frontend/tsconfig.json."""
    links = set()
    for target in TS_IMPORT.findall(source):
        if target.startswith("."):
            base = posixpath.normpath(posixpath.join(posixpath.dirname(path), target))
        elif target.startswith("@/") and follow_alias:
            base = f"{alias_root}/{target[2:]}"
        else:
            continue
        found = next((base + end for end in TS_ENDINGS if base + end in files), None)
        links.add(found)
    return links - {None}


def all_links(repo, follow_submodules=True, follow_alias=True, include_tests=False):
    listing = subprocess.run(
        ["git", "-C", str(repo), "ls-files"], capture_output=True, text=True, check=True
    ).stdout.splitlines()
    files = {f for f in listing if include_tests or not TEST_FILE.search(f)}
    links = set()
    for path in sorted(f for f in files if CODE_FILE.search(f)):
        source = (Path(repo) / path).read_text(encoding="utf-8")
        if path.endswith(".py"):
            targets = python_links(source, files, follow_submodules=follow_submodules)
        else:
            targets = typescript_links(source, path, files, follow_alias=follow_alias)
        links |= {(path, target) for target in targets if target != path}
    return links


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("repo")
    repo = parser.parse_args().repo
    real = all_links(repo)
    simple = all_links(repo, follow_submodules=False, follow_alias=False)
    for name, links in (("All real links", real), ("Without shortcuts", simple)):
        connected = {end for link in links for end in link}
        print(f"{name}: {len(links)} links, {len(connected)} connected files")
        for area in ("backend", "frontend", "packages"):
            print(f"    {area}: {sum(link[0].startswith(area) for link in links)}")
    print(f"In both: {len(real & simple)}. Missing: {len(real - simple)}. Wrong target: {len(simple - real)}")
    for source, target in sorted(simple - real):
        print(f"    wrong target: {source} -> {target}")
    print("Real importers of backend/app/crud.py:")
    for source, target in sorted(real):
        if target == "backend/app/crud.py":
            print(f"    {source}")


if __name__ == "__main__":
    main()
