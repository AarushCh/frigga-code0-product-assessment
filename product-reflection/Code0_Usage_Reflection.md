# Code0 Usage Reflection

| | |
| --- | --- |
| **Author** | Ch Aarush Udbhav |
| **Product** | Code0 (CodeZero) 2.3.5, in Antigravity IDE, with control checks in VS Code |
| **Repository** | `fastapi/full-stack-fastapi-template`, commit `1924503` |
| **Status** | Final draft. The facts come from my recorded sessions; the Learning paragraphs are my own |
| **AI assistance** | Claude Code assisted with repository analysis, supporting verification scripts, research organisation, and document drafting. ChatGPT assisted with critical review of product findings and documents, and drafting of learning-reflection text.<br><br>I personally conducted the Code0 product exploration, reviewed the findings and supporting evidence, made the product decisions, and take responsibility for the final submission. |

Four real uses of Code0, each with a question whose answer I had already worked out from the source code. Verification used Git searches and two small scripts, run outside Code0. Evidence IDs point to the [Evidence Register](../evidence/Evidence_Register.md). The exact prompts and records are in the Experiment Worksheet (not published).

---

## Example 1. Planning a change across the stack (X6, run A)

**Objective.** I wanted to see whether Code0 could plan a rename that touches the API, the database, the frontend and the tests, and whether the plan would say what it left out.

**Action.** Before adding the repository to Code0, I asked:

```text
/plan Rename the user field full_name to display_name everywhere: API, database, frontend and tests.
```

Code0 asked whether the on-screen text should change too. I answered: change it to "Display name". I opened the plan in Tasks and did **not** approve it.

**How Code0 helped.**

- It asked one relevant question, with a recommendation, before writing the plan (O-010).
- The plan covered a new database migration and explained why an automatic one would delete existing names. It also covered regenerating the frontend client, all frontend and test files, and leaving old migrations alone (O-009, O-013).
- It said what was out of scope and why, and ended with a search that would show anything left over (O-014).
- Approval would fix the 12 commands the agent may run, "and nothing else" (O-017). This is stated by Code0; I did not test it, because I did not approve.

**Result.** All 24 files that contain any form of `full_name` were either changed or listed as left alone, with a reason (O-013). No file changed during planning (O-012).

**Independent verification.** A Git search for every form of the name was compared with the plan, file by file, and the line numbers the plan quoted were checked. `git status` afterwards confirmed that nothing had changed.

**Evaluation.**

- *Worked:* the plan was complete and careful.
- *Could improve:* the approval screen did not say that nothing was indexed, showed no warnings, and summarised the checks as proving "nothing was missed". Two cautions stayed in the chat (O-018, O-019). Code0's own check replied "No issues found" with nothing indexed (O-016). The plan was also still offered for approval in the Tasks panel the next day (O-073).

**Learning.** This experiment taught me that a detailed AI-generated plan is not necessarily a fully informed plan. The rename plan correctly identified all 24 affected files, but it was created while Code0 had no repository indexed. This showed me that I should not judge a plan only by how detailed or technically correct it looks. I also need to understand what information it was based on, what it could not access, and what actions approval will allow. Going forward, I would check the repository, commit and indexing status before relying on a proposed change, and review its risks and commands before approving it.

---

## Example 2. Tracing an indirect dependency (X3)

**Objective.** I wanted to know which API routes depend on the login check `get_current_user`, directly or indirectly. A name search finds only 2 lines, but 17 of the 23 routes depend on it through the `CurrentUser` type shortcut defined on line 49.

**Action.** I asked:

```text
Which API routes depend on get_current_user in backend/app/api/deps.py, directly or indirectly? Give the total and list them.
```

Then I asked: "Which repositories and which commit did you search for that answer? Could anything have been missed?" I ran this twice without an index and once with one.

**How Code0 helped.**

- Every time, the answer gave the correct total, 17 of 23, with correct line numbers, in about 20 to 30 seconds (O-021, O-028, O-051, O-053).
- When asked, it named the repository, branch, commit and method, listed what it could not see, and corrected a wrong table heading of its own (O-025).

**Result.** Correct answers each time. But Code0's own reference search returned 0 for `get_current_user` in all three runs (O-022, O-028, O-047). With the index, its route list had 18 of the 23 routes (O-048). The agent noticed both problems and read the files itself (O-051).

**Independent verification.** Every listed route was compared with the answer key, built from the source by [`ground_truth.py`](../tools/ground_truth.py). The reference-search reply in the session record was checked against the two lines where the name appears (`deps.py:30` and `deps.py:49`). Code0's route list was compared with the script's list: all 5 missed routes have their path on the line after the decorator (O-048, O-049).

**Evaluation.**

- *Worked:* the final answer, and its honesty about the search once I asked.
- *Could improve:* without the index, the first answer did not say that nothing was indexed (O-024, O-029). Frigga advises users to ask what was searched (E-016), but the answer depended on me asking. The 5 missed routes were all administrator-only (O-049), and the tool gave no warning.

**Learning.** This experiment helped me understand that dependencies are not always direct. In the FastAPI project, 17 routes depended on `get_current_user`: 11 directly through the `CurrentUser` dependency and six indirectly through `get_current_active_superuser`. This taught me why understanding a codebase requires following relationships across functions and modules instead of simply searching for a particular function name. I also learned the importance of defining the scope of an answer: identifying 17 dependent routes in one repository and commit does not establish that the same is true across an entire organisation.

---

## Example 3. Telling same-named functions apart (X1 and two control checks)

**Objective.** Three different functions in this repository are called `create_user`. I wanted the callers of only the one in `crud.py`.

**Action.** I asked:

```text
List every place in the application code (not tests) that calls the create_user function defined in backend/app/crud.py. Give file and line for each. Leave out other functions that have the same name.
```

I asked it four times: without an index, with an index, in VS Code instead of Antigravity, and in a copy of the repository in a folder path without spaces.

**How Code0 helped.** Each time it listed exactly the three correct callers, `init_db` in `db.py:33`, and `create_user` and `register_user` in `users.py`. It named the two other `create_user` functions and explained why it left them out (O-032, O-057, O-058, O-066).

**Result.** All four answers were correct. In every run, Code0's reference search returned 0 for `create_user`. Without an index, plain text search did too (O-033). Across all my sessions, that made 7 wrong zeros in 7 calls (O-066). The two control checks showed that Antigravity and the space in my folder path were not the cause (O-058, O-066).

**Independent verification.** The three callers were checked against the answer key. A Git search found `create_user` on 30 lines, so a 0 could not be right. The tool replies in the session records showed the exact count and the source each one named.

**Evaluation.**

- *Worked:* the agent's reasoning about same-named functions. Its answer in the control check said "CodeZero's reference lookup returned nothing, so the list doesn't rely on it" (O-066).
- *Could improve:* the zero arrived with no warning, and the step label read "Found uses of `create_user`" (O-036). Expanding that step showed the real reply, `"count": 0`, with its source but no warning (O-075, `X1-2.png`). One answer suggested the repository had been indexed when it had not (O-035). The safeguard was the agent, not Code0.

**Learning.** This experiment taught me that finding every occurrence of a function name is different from identifying every call to a particular function. The `create_user` function defined in `backend/app/crud.py` had three application-level call sites, while other functions with the same name did not necessarily call that implementation. Understanding the result required distinguishing actual function calls from similarly named definitions and reading the surrounding code. I now better understand why context and function relationships matter when investigating software, particularly when multiple modules contain similarly named functions.

---

## Example 4. Checking the Code Graph against the real imports (X4)

**Objective.** Frigga advises opening the Graph before splitting a module, because "its incoming imports show who depends on which part" (E-034). I wanted to know whether the graph's dependents were right.

**Action.** In Antigravity IDE, I opened Graph, switched to Files, and selected `deps.py`, `models.py`, `crud.py` and `routes/users.py`. I switched on the data layer. I looked for an impact action in the graph, the Command Palette and the file right-click menu.

**How Code0 helped.**

- The Modules view was easy to read, and the legend helped (O-069).
- The graph told me it was hiding 41 unconnected files, and that it found no links between services (O-061).
- `deps.py` and `models.py` showed the right number of dependents for application code (O-065).
- The data layer found the `user` and `item` tables (O-068).

**Result.**

- The Files view showed 111 import links. My script counts 318 outside tests (O-062).
- `crud.py` showed "nothing here imports it", although three files import it. They were drawn to an empty `__init__.py` instead. `routes/users.py` showed the same pattern (O-064, O-072).
- The tables were linked only to one migration, not to the four files that write rows (O-068). That this is because only that migration has raw SQL is a hypothesis.
- I found no dedicated impact entry point in the places I checked (O-070, O-071, O-074). Impact is documented as a Chat and Graph workflow (E-036).

**Independent verification.** [`import_links.py`](../tools/import_links.py) counted the import links and predicted seven wrong links. Code0's panels confirmed six directly (`X4-5.png` to `X4-10.png`), and the seventh matched the `users.py` panel (`X4-13.png`). The source was read to find which files add and delete rows.

**Evaluation.**

- *Worked:* the Modules view, the legend, the hidden-files note, and the highlighting of a selected file's own links.
- *Could improve:* the Files view was hard to read, with overlapping labels and crossing lines (O-069). For refactoring, the graph should not show "nothing imports it" when that is not true, or at least should say which imports it could not resolve.

**Learning.** Exploring Code0's Graph helped me understand how visual representations can make a software project easier to navigate. The Modules view was useful for identifying major areas such as the backend, frontend and packages, while the Files view helped me inspect individual dependencies. However, the experiment also showed me that a graph is only as reliable as the relationships it manages to identify. Some actual dependencies were missing or attributed to the wrong files, including relationships involving `crud.py` and the data layer. I learned to use a dependency graph as a starting point for understanding architecture rather than treating it as the complete source of truth. Important relationships still need to be verified against the actual source code.

