# Feature Proposal 2: Reliable Dependents in the Code Graph

Assessment item S4, proposal 2 of 3. Built from opportunity OPP-04 and the import parts of OPP-07 in [Product_Opportunities.md](../product-strategy/Product_Opportunities.md). Evidence IDs refer to the [Evidence Register](../evidence/Evidence_Register.md).

## 1. Feature identity

| | |
| --- | --- |
| **Name** | Reliable Dependents |
| **One-line proposition** | Code0 (CodeZero)'s Graph follows the import styles real projects use, and says how many links it could not resolve, so that "nothing here imports it" is true when it appears. |
| **Priority** | High |
| **Target release scope** | MVP in one minor release: Python package imports, TypeScript path shortcuts, and an unresolved-link count. Data-layer links and a path view follow in a later release |

## 2. Problem statement

Frigga tells developers to open the Graph at file level before splitting a module, because "its incoming imports show who depends on which part" (E-034).

In the repository we tested, the Graph showed **111 import links between files. Our script counted 318**, leaving out test files (O-062). The 318 is our script's count, not a hand-checked ground truth. The script has its own rules and unit tests, and its predictions matched Code0's panels for every file we opened (O-064, O-072). On that basis, two import styles were not followed.

1. **Python package imports.** `from app import crud` was linked to the package's empty `__init__.py` instead of to `crud.py`. As a result, the panels for `crud.py` and `routes/users.py` both said "nothing here imports it". In fact, three files import `crud.py` and `api/main.py` imports `users.py` (O-064, O-072). A script predicted seven such wrong links. Code0's own panels showed six of them directly, and the `users.py` panel is consistent with the seventh (O-072).
2. **TypeScript path shortcuts.** Imports written as `@/components/...`, a shortcut defined in `frontend/tsconfig.json`, appear not to be followed. The frontend showed 60 links instead of 263 (O-063).

With the data layer on, the `user` and `item` tables were linked to one migration file. None of the four application files that write rows was linked (O-068), although the guide says the Graph shows "the code that reads or writes them" (E-035).

The Graph already reports some of its own limits well: "41 unconnected hidden" and "no service-to-service edges found" (O-061). **It does not report imports it could not resolve.** So a file that is in use can look safe to change.

## 3. Target users

| User | When they meet the problem |
| --- | --- |
| Developer planning a refactor or module split | Checks "Depended on by" to decide what will break, as Frigga's guide advises |
| Developer new to a codebase | Uses the Graph to learn the structure, and cannot tell missing links from real independence |
| Lead reviewing a change | Uses incoming links to judge how far a change reaches |

## 4. Current experience

1. The developer opens Graph, switches to Files and selects `crud.py`.
2. The panel says "0 in · nothing here imports it" (`X4-7.png`).
3. If they trust it, they may treat `crud.py` as safe to change. If they doubt it, they must search the code by hand, which the Graph was meant to save.
4. The Files view is dense. Labels overlap and lines cross, so the tester had to select files one at a time to follow links (O-069). Selecting a file already highlights its own links (`X4-5.png`). What is missing is a way to follow a chain across several files.

## 5. Proposed solution

1. **Resolve Python `from package import name` the way Python does.** At run time, Python first looks for `name` as an attribute of the package. That attribute is set by the package's `__init__.py`, for example by a definition or a re-export such as `from .users import create_user`. Only if there is no such attribute does Python import `package/name` as a submodule. A static resolver should follow the same order:
   - If `__init__.py` binds `name`, by a definition or a re-export, link to the file where `name` is finally defined, following re-exports.
   - Otherwise, if `package/name.py` or `package/name/` exists, link to that submodule. This covers our repository, where `app/__init__.py` is empty and `crud` is a submodule.
   - Namespace packages have no `__init__.py`, so only submodules apply.
   - If neither rule finds a target, for example because names are added at run time through `__getattr__`, record the import as unresolved. Do not guess.
   - The package's `__init__.py` does run when the import runs. It can be shown as a lighter "package initialiser" link, but not as the file that is depended on.
2. **Follow TypeScript and JavaScript path shortcuts.** Read `paths` and `baseUrl` from `tsconfig.json` or `jsconfig.json`, so that `@/*` resolves to `./src/*`.
3. **Count and show unresolved imports.** An **unresolved import** is an import the indexer *detected* in a file but could not map to a file in the indexed repositories. Imports that resolve to the standard library or to third-party packages are not counted. The count cannot include dependencies that were never detected, such as names built at run time. So "0 unresolved" means no known gaps among detected imports, not that every dependency was found. The status bar reads, for example, "77 nodes · 300 edges · 12 imports not resolved". Each file panel gives its own count.
4. **Honest empty state.** The panel says "No resolved imports found", never "nothing here imports it". If the repository has unresolved imports, it adds "12 detected imports in this repository could not be resolved [show]".
5. **Later:**
   - Link tables to the application code that writes them through the ORM, such as `session.add` in SQLModel or SQLAlchemy.
   - A path view: pick two files and see the chain of imports between them, answering the tester's request for "clearer dependency paths" (O-069).

## 6. User workflow

1. Arjun, an illustrative developer (not a real user), plans to split `crud.py` into `crud/users.py` and `crud/items.py`.
2. They open Graph → Files and selects `crud.py`. The panel reads "3 in · 2 out": `login.py`, `users.py` and `db.py` depend on it.
3. They click `users.py`, see which `crud` functions it uses, and plan the split around those callers.
4. The status bar shows "0 imports not resolved". They know this covers the imports Code0 detected, not code that loads modules by name at run time.
5. In another repository, the status bar shows "7 imports not resolved". They open the list, see that these are dynamic imports, and check them by hand.

## 7. Expected benefits

| For | Benefit |
| --- | --- |
| Individual developers | "Depended on by" becomes usable for the safety check Frigga recommends. Unresolved links are visible instead of silent |
| Engineering teams | Shared graphs stop teaching new members a wrong structure |
| CodeZero | The Graph is a headline feature, and the base for the documented impact workflow (E-036). Making it correct strengthens both |
| Frigga's positioning | Frigga's strongest promise is understanding before change. A graph that admits its gaps fits a company that already reports coverage in Vörr (E-017) |

## 8. Technical considerations

| Topic | Notes |
| --- | --- |
| Required components | An import resolver for Python packages and tsconfig paths. An unresolved-import counter per file and per repository. Panel and status-bar text. For the later phase, ORM write detection for each supported framework |
| Dependencies | The local indexer (E-010) and the parsers for both languages (E-012). Existing repositories must be re-indexed after release |
| Integration points | The code map sent to Frigga's server already carries imports (E-010), so the team graph and Chat's tools gain the fix too |
| Data requirements | Proposed: no new kind of data leaves the machine. This is a requirement to verify, not observed behaviour. The counts are numbers. File paths are already part of the code map |
| Technical challenges | Following re-export chains through `__init__.py` files. Namespace packages. Package attributes set at run time, which stay unresolved. Several tsconfig files in monorepos. Dynamic imports, which can be counted when detected but not resolved |
| Privacy and security | Unchanged. The resolver runs locally, like the current indexer |
| How we know it is achievable | Our 96-line script reproduced the Graph's exact totals (111 links, 77 files) by turning these two rules off. With them on, it found 318 links (O-062). The script is simpler than the rule above: it links to a submodule when one exists and otherwise to the package, does not follow re-exports, and skips relative imports. That was enough to match Code0's totals here, but it is not a general resolver. Code0's own indexer was not inspected |

## 9. Success metrics

| Type | Metric |
| --- | --- |
| Primary | **Link recall** on benchmark repositories with hand-checked imports: real links shown, as a share of all real links. **Observed, script-based comparison on one repository:** 111 shown against the script's 318 |
| Primary | **Link precision** on the same benchmark: links shown that are real and point at the right file, as a share of all links shown. It guards against the fix adding wrong links. **Observed, script-based:** 104 of the 111 links agree with the script; the other 7 point at an `__init__.py` instead of the imported module (O-064, O-072) |
| Supporting | Share of files shown with "0 in" that do have importers. Today it includes `crud.py` and `users.py` (O-064, O-072) |
| Supporting | Median unresolved-import count per repository after release |
| Adoption | Use of "Depended on by" before a plan is approved: graph views of a file that is later changed by a plan |
| User experience | Five short usability sessions: given a file to split, can the user list its dependents from the Graph alone? |
| Guardrail | Indexing time per 1,000 files. It must not rise noticeably; indexing took about 3 seconds for 220 files (O-043) |
| Guardrail | Precision must not fall after release. **Proposed threshold:** no lower than before the change, on the benchmark |

## 10. Risks and limitations

- **Some imports can never be resolved statically,** such as names built at runtime. This is why the count matters as much as the fix.
- **A re-index is needed.** Users will see link counts jump after the update. A short note should explain why.
- **A denser Files view.** Three times as many links makes the current layout harder to read (O-069). The path view and filters become more important, not less.
- **Test files.** Tests are left out of the Graph today, without a note (O-065). Whether to include them, or simply say they are left out, is an open question.
- **Evidence limits.** This was tested in one repository, in one editor (Antigravity IDE), on Windows. The cause of the data-layer gap is a hypothesis (O-068).

## 11. MVP scope

| In the MVP | Later |
| --- | --- |
| Python `from package import name` resolution in Python's order: package attribute and re-export first, then submodule | ORM write links to tables (O-068) |
| tsconfig and jsconfig `paths` resolution | Path view between two files |
| Unresolved-import count in the status bar and file panels | Unresolved list with reasons, inside an "Index health" view (OPP-07) |
| Replace "nothing here imports it" while unresolved imports exist | Note when test files are left out |
| Re-index prompt after upgrade | Other languages' module rules (Go, Java, C#) |
