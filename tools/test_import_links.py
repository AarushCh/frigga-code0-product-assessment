import unittest

from import_links import python_links, typescript_links

FILES = {
    "backend/app/__init__.py",
    "backend/app/crud.py",
    "backend/app/models.py",
    "frontend/src/client/index.ts",
    "frontend/src/utils.ts",
}


class PythonLinks(unittest.TestCase):
    def test_module_import_reaches_the_submodule(self):
        self.assertEqual(python_links("from app import crud", FILES), {"backend/app/crud.py"})

    def test_simple_rule_stops_at_the_package(self):
        links = python_links("from app import crud", FILES, follow_submodules=False)
        self.assertEqual(links, {"backend/app/__init__.py"})

    def test_name_import_is_the_same_under_both_rules(self):
        for follow in (True, False):
            links = python_links("from app.models import User", FILES, follow_submodules=follow)
            self.assertEqual(links, {"backend/app/models.py"})

    def test_third_party_imports_are_ignored(self):
        self.assertEqual(python_links("import jwt\nfrom fastapi import Depends", FILES), set())

    def test_python_314_except_is_accepted(self):
        source = "try:\n    pass\nexcept A, B:\n    from app import crud\n"
        self.assertEqual(python_links(source, FILES), {"backend/app/crud.py"})


class TypescriptLinks(unittest.TestCase):
    PATH = "frontend/src/routes/login.tsx"

    def test_alias_is_followed_only_when_asked(self):
        source = 'import { UsersService } from "@/client"'
        self.assertEqual(typescript_links(source, self.PATH, FILES), {"frontend/src/client/index.ts"})
        self.assertEqual(typescript_links(source, self.PATH, FILES, follow_alias=False), set())

    def test_relative_import_is_always_followed(self):
        links = typescript_links('import { x } from "../utils"', self.PATH, FILES, follow_alias=False)
        self.assertEqual(links, {"frontend/src/utils.ts"})

    def test_package_import_is_ignored(self):
        self.assertEqual(typescript_links('import React from "react"', self.PATH, FILES), set())


if __name__ == "__main__":
    unittest.main()
