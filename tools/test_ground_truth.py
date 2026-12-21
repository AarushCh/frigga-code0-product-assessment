"""Tests for ground_truth.py. Run: python -m unittest discover -s tools -v"""

import tempfile
import textwrap
import unittest
from pathlib import Path

from ground_truth import SymbolGraph, find_routes, name_matches, parse_source

FILES = {
    "app/crud.py": """
        def create_user(): ...
        def create_item(): ...
    """,
    "app/deps.py": """
        from typing import Annotated
        def get_user(): ...
        CurrentUser = Annotated[object, Depends(get_user)]
    """,
    "app/routes.py": """
        from app import crud
        from app.deps import CurrentUser
        router = APIRouter(prefix="/users")

        @router.post("/")
        def create_user(who: CurrentUser):
            return crud.create_user()

        @router.get("/{id}")
        def create_item(who: CurrentUser):
            return None
    """,
    "tests/test_crud.py": """
        from app.crud import create_item as make
        def test_make():
            make()
    """,
}


class GroundTruthTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        for name, body in FILES.items():
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(textwrap.dedent(body), encoding="utf-8")
        self.files = sorted(self.root.rglob("*.py"))
        self.graph = SymbolGraph.build(self.root, self.files)

    def test_separates_functions_that_share_a_name(self):
        callers = self.graph.direct_dependents("app.crud.create_user")
        self.assertEqual(callers, {"app.routes.create_user"})

    def test_resolves_renamed_imports(self):
        callers = self.graph.direct_dependents("app.crud.create_item")
        self.assertEqual(callers, {"tests.test_crud.test_make"})

    def test_follows_dependency_injection_aliases(self):
        impact = self.graph.impact("app.deps.get_user")
        self.assertIn("app.routes.create_item", impact)
        self.assertNotIn("app.crud.create_user", impact)

    def test_unknown_symbol_is_an_error_not_an_empty_result(self):
        with self.assertRaises(KeyError):
            self.graph.impact("app.crud.missing")

    def test_finds_routes_with_prefix(self):
        routes = {(r.method, r.path) for r in find_routes(self.root, self.files)}
        self.assertEqual(routes, {("POST", "/users/"), ("GET", "/users/{id}")})

    def test_name_match_counts_every_textual_hit(self):
        hits = name_matches(self.root, self.files, "create_user")
        self.assertEqual(len(hits), 3)

    def test_parses_unparenthesised_except(self):
        tree = parse_source("try:\n    pass\nexcept A, B:\n    pass\n")
        self.assertEqual(tree.body[0].handlers[0].lineno, 3)


if __name__ == "__main__":
    unittest.main()
