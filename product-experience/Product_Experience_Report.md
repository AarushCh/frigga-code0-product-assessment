# Product Experience Report: Code0 (CodeZero) 2.3.5

| | |
| --- | --- |
| **Author** | Ch Aarush Udbhav, candidate for the Product Management Internship |
| **Product** | Code0 (CodeZero) by Frigga Cloud Labs, VS Code extension `frigga.code0`, version 2.3.5 |
| **Testing period** | 20 and 21 December 2026 |
| **Repository** | [fastapi/full-stack-fastapi-template](https://github.com/fastapi/full-stack-fastapi-template), commit `1924503` |
| **Related documents** | [Evidence Register](../evidence/Evidence_Register.md), [Capability Audit](Capability_Audit.md), Experiment Worksheet (not published), [Opportunities](../product-strategy/Product_Opportunities.md), [PRD](../prd/Product_Requirements_Document.md) |

**How to read the evidence.** IDs such as O-066 or E-016 point to rows in the Evidence Register. **O-** rows were observed in my own Code0 sessions. **E-** rows are what Frigga's documents say. **D-** rows are places where those documents disagree. Each row states its limits.

## Summary

Every final answer in my tests was correct. That was the work of the Claude Code agent inside Code0, which checked the source files itself; it was not because Code0's search results were correct. It found the exact callers of a function that shares its name with two others. It traced an indirect login check to 17 of 23 routes. It also wrote a rename plan that covered all 24 affected files. Set-up was quick, and Code0 said clearly what would leave my machine before anything did.

Several of Code0's own search results were wrong. Its reference search returned 0 for names that exist, in all 7 calls I made. Its route list missed 5 of 23 routes. Its file graph showed 111 import links where a script finds 318, and 7 of the 111 pointed at the wrong file. None of these said it might be incomplete. The raw search reply can be opened from a collapsed step in the chat, and it does show the count and source (O-075). But it is hidden by default, the label above it can say the opposite, and nothing in it marks a zero as possibly wrong. Code0 already records much of what it would need to say so (O-052, O-055).

My main conclusion: **Code0's next gain is less about new features and more about showing honestly what each answer rests on.** That is the basis of my opportunity list and my PRD.

## 1. Product overview

Code0 is a VS Code extension that helps developers and AI coding agents understand code before changing it. It indexes the repositories a team adds, answers questions in a chat, maps code in a graph, and puts larger changes through a plan that a person approves (E-018).

The work is split in two (E-009):

- **Code0 owns the context:** the code map, relationships and plans.
- **A coding agent does the work:** Claude Code, Codex, Copilot, Cursor, or free models through OpenRouter (E-008).

Indexing runs on the developer's machine. A code map, made of names, imports, routes and table names, goes to Frigga's server. File contents do not (E-010, O-042).

Code0 is aimed at "engineering teams whose systems span many repositories, services and cloud accounts", and at "the engineering leads who review their changes" (E-037).

## 2. Selected repository

I chose `fastapi/full-stack-fastapi-template`: a FastAPI backend, a PostgreSQL database and a React frontend, with 253 files and 23 API routes. One of the 23, `POST /private/users/`, is development-only: it is registered only when `FASTAPI_ENV` is `development` (`backend/app/api/main.py:13`). The checkout I tested sets that value in its `.env` file, so all 23 routes were present. I compared it with four other candidates ([Repository Selection](Repository_Selection.md)).

**Why it fits:**

- It has routes, tables and a frontend, which exercise Code0's main features.
- Both of its languages, Python and TypeScript, are among the languages Frigga documents as supported (E-012). Support did not mean complete results: my tests still found missing and misdirected dependency links (O-062 to O-064, O-072).
- It is small enough that every answer can be marked right or wrong against the source code.
- It contains natural hard cases. Three different functions are called `create_user`. Login checks are attached indirectly. The frontend calls the backend through generated code.

**What it cannot show:** links between repositories, Code0's headline feature, and behaviour at large scale.

## 3. Exploration methodology

| Step | What I did |
| --- | --- |
| 1. Read the documentation | Frigga's README, FAQ, guides and product page. I recorded what Code0 is meant to do (E-001 to E-037) and where the documents disagree (D1 to D7) |
| 2. Built an answer key first | Before Code0 was used, the expected answers were established from the source code: callers, routes, imports and the files a rename touches (K1 to K8). They came from reading the source and from two small Python scripts, [`ground_truth.py`](../tools/ground_truth.py) and [`import_links.py`](../tools/import_links.py). The scripts were written and run with the help of Claude Code, and their results were checked against the source files where they mattered. Without an answer key, a confident wrong answer would look like a right one |
| 3. Ran set experiments | Each experiment had a fixed question and a known correct answer (recorded in the Experiment Worksheet, not published). I asked the questions before and after indexing, to see what the index added |
| 4. Recorded the evidence | I took the screenshots and wrote down my own observations. Code0's output log and the coding agent's local session records were then read to confirm exact counts, times and tool replies. Every claim in this report has an evidence ID |
| 5. Control checks | I repeated one question in VS Code, and then in a folder path without spaces, to rule out my editor and my folder as causes (O-058, O-066) |

**Test conditions:**

- **Editor:** Antigravity IDE, built on VS Code, with Code0 2.3.5 installed from the VSIX file. Control checks in VS Code 1.151.1. Frigga documents VS Code only (E-006).
- **Agent:** Claude Code with Claude Opus 5.5.
- **Computer:** one Windows 11 computer.
- **My own set-up:** my personal Claude Code rules, hooks and skills load inside Code0's agent (O-006). I switched off two plugins that pass notes between chats, so that earlier answers could not leak into later tests.
- **Not done:** no interviews with Code0 users, and no comparison with plain Claude Code. Some planned experiments were cut for time (section 4).

## 4. Capabilities explored

The [Capability Audit](Capability_Audit.md) lists 52 features. I explored 19 at least partly and tested 18 at least partly. Four were tested fully.

| Area | Explored | Main result | Evidence |
| --- | --- | --- | --- |
| Install, sign-in, first run | Yes | Signed in 9 seconds after start, with no seat step | O-001 to O-003, O-045 |
| Adding and indexing a repository | Yes | Clear sharing notice. 220 files indexed in about 3 seconds | O-040 to O-044 |
| Chat answers | Yes: three questions (X1, X3, X7), each before and after indexing | Every final answer correct | O-021, O-032, O-051, O-057, O-066 |
| Code0's search tools (reference, text, routes, repository list) | Yes, through the agent's tool calls | Wrong zeros, 7 of 7. Route list 18 of 23 | O-022 to O-066, O-048 |
| Planning and approval (`/plan`) | Yes, one plan, not approved | Plan covered all 24 affected files. Approval screen did not show what the plan rested on | O-008 to O-019 |
| Code Graph: Modules, Files, detail panel, data layer | Yes | Correct for some files, missing about two thirds of import links | O-061 to O-072 |
| Impact analysis | Searched for an entry point | Documented as a Chat and Graph workflow (E-036). No dedicated entry point found in the places I checked | O-070, O-071, O-074 |
| Agent memory (diary notes) | Seen | The agent saved notes about my tests by itself | O-020, O-027, O-046 |

**Not tested**, and not claimed in this report: Feature Mapping, Git Tree and Blame, the specialist agents, skills inside a repository, running an approved task, Normal and Coffee modes, OpenRouter, links between repositories, and a large repository.

## 5. Positive observations

1. **The sharing notice is honest and well placed.** Before anything left my machine, a notice said "only the index leaves this machine — names, signatures and how the files connect — never the source". It had Share and Cancel buttons and explained how to remove a repository (O-042, `X0-6.png`).
2. **Set-up was fast.** I was signed in 9 seconds after Code0 started (O-002); whether an earlier browser sign-in was reused is not recorded. Indexing took about 3 seconds for 220 files (O-043), and the status updated by itself (O-044). No seat, payment or administrator step appeared (O-045); a seat may have been granted automatically.
3. **The final answers were correct every time.** These answers came from the Claude Code agent reading the files, often after Code0's own search returned nothing (see friction 1). The chat listed the three real callers of `crud.create_user` and explained why it left out two other functions with the same name (O-032). It traced the indirect login check to exactly 17 of 23 routes, with correct line numbers (O-021, O-051).
4. **Planning was careful.** Before writing the rename plan, Code0 asked one relevant question and offered a recommendation (O-010). The plan covered all 24 files that use the field, including one the type checker would not catch (O-013). It said what was out of scope and why (O-014). No file changed before approval (O-012).
5. **Code0 sometimes said what it could not see.** For a function that does not exist, the answer named the repository searched and said other repositories could not be checked (O-034, O-057). When asked, it named the branch, commit and blind spots, and corrected its own table (O-025).
6. **The graph explains itself.** It has a legend, says how many unconnected files it hides, and says when it found no links between services (O-061). The Modules view was easy to read (O-069), and the counts for `deps.py` and `models.py` match the application code (O-065).
7. **The foundations for honest coverage already exist.** The index record holds status, commit, file count and last error (O-052). One search path already lists repositories it did not search, with a reason (O-055).

## 6. Friction points

| # | Friction | Why it matters | Evidence |
| --- | --- | --- | --- |
| 1 | **Reference search returned 0 for names that exist, in all 7 calls I made**, before and after indexing, in two editors and two folders. No warning came with the zero. Plain text search did the same once | "Nothing uses this" is the answer that leads people to delete code that is in use. The agent caught it every time, but nothing in Code0 ensures that | O-022, O-028, O-033, O-047, O-054, O-058, O-066 |
| 2 | **Step labels can contradict the result.** The chat showed "Found uses of `create_user`" for a search that found none. Expanding the row shows the real reply: `"count": 0`, `"truncated": false` and the source, with no warning (`X1-2.png`) | A glance at the labels suggests success. The truth is available, but only one click down, as raw data | O-036, O-075 |
| 3 | **The route list missed 5 of 23 routes without saying so.** All 5 have the path on the line after the decorator. All are administrator-only | The most sensitive routes are the ones left out | O-048, O-049 |
| 4 | **The graph showed 111 import links between files; a script finds 318** outside tests. Of the 111 links shown, 104 match links the script also finds. The other 7 point the wrong way: they credit an import to an empty `__init__.py` file instead of the module actually imported. As a result, `crud.py` and `routes/users.py` are shown with no dependents, although files import them. This is a comparison with a script, not with a complete, hand-checked list of every link. Six of the 7 were confirmed in Code0's own panels, and the seventh is consistent with the `users.py` panel | Frigga tells users to check incoming imports before splitting a module (E-034). Here they would be told nothing depends on it | O-062 to O-064, O-072 |
| 5 | **The data layer links the tables only to one migration.** None of the four files that write rows is linked | The guide promises "the code that reads or writes them" (E-035). Why only that migration is linked is a hypothesis: it is the one with raw SQL | O-068 |
| 6 | **Whether an answer says what it searched depends on the agent.** One answer said plainly that nothing was indexed; another implied the opposite | The same product state gave different levels of openness | O-024, O-034, O-035 |
| 7 | **The approval screen does not show what the plan rests on.** With nothing indexed, it showed an active "Approve plan" button, no warnings, and a summary saying the checks "prove nothing was missed". Two cautions stayed in the chat. Code0's own check said "No issues found" | Approval is the moment a person hands over control | O-008, O-016, O-018, O-019 |
| 8 | **Repository discovery stopped early, and only the log said so** ("read 4000 directories") | A user would not know whether a repository was missed | O-067 |
| 9 | **The token figure on screen does not match Claude Code's session record, and the screen does not say what it counts.** A greeting showed 144 tokens, which equals the input and output tokens in the record; the record also shows 79,486 tokens written to the cache. In three other first turns, the screen showed about 1.2k more than the record's input and output tokens | What each figure measures is not established, so this is not evidence that billable usage is under-reported. It does mean a user cannot tell from the screen what the number includes | O-005, O-011, O-038 |
| 10 | **An old plan stayed in the Tasks panel the next day,** with an active "Approve plan" button, beside unrelated work | A plan could be approved out of context | O-030, O-073 |

## 7. Developer problems

These are the problems the friction points create for a developer. They come from my own sessions and Frigga's own guidance, **not from interviews**.

1. **"Is it safe to change this?"** The developer needs to know who uses a function, route or table. Today a wrong "nothing" looks the same as a true one (friction 1 to 4).
2. **"What did this answer rest on?"** Frigga tells users to ask which repositories were searched before trusting "nothing calls this" (E-016). This puts the burden on the user to know the right follow-up question.
3. **"Can I approve this plan?"** A lead reviewing a plan they did not watch being made cannot see whether it was built with or without an index (friction 7).
4. **"Where do I start?"** As a new user, I could not find where to add a repository after about 30 minutes, because it sits in a separate Files view (O-039).

## 8. Usability observations

- **Finding the Files view.** The main CodeZero tab shows Git Tree, Chat, Functions, Tasks and Graph. Adding a repository happens in a separate Files view behind the activity-bar icon (O-039).
- **Status text is cut off.** "open here · not indexed by CodeZero" was cut to "open here · n…" at the default sidebar width (O-040).
- **The empty chat assumes a repository.** With no repository open, the box still said "Ask about this repo…", with no hint on how to add one (O-004).
- **The Files graph is hard to read.** My own note: the Modules view "was relatively easy to understand", but the Files view "was considerably harder to read", with "overlapping labels and crossing connections" (O-069). Selecting a file does highlight its direct links (`X4-5.png`). The gap is in seeing paths across several files.
- **No single entry point for impact.** Impact is documented as a three-step Chat and Graph workflow (E-036). I found no dedicated entry in the Command Palette, the graph panel, or the file right-click menu (O-070, O-071, O-074). These are negative searches in the places I checked, not proof that impact analysis is missing.
- **Graph nodes have no right-click menu** (O-071).

## 9. Product opportunities

The full list of 13 opportunities, scored by user impact and technical feasibility, is in [Product_Opportunities.md](../product-strategy/Product_Opportunities.md). The four rated High:

| ID | Opportunity | Based on |
| --- | --- | --- |
| OPP-01 | Never return a bare zero: check a 0 before returning it | Friction 1 and 2 |
| OPP-02 | Show people what each answer was based on | Friction 6, E-016 |
| OPP-03 | Show the plan's basis and cautions on the approval screen | Friction 7 |
| OPP-04 | A dependency graph you can rely on before a refactor | Friction 4 and 5 |

Three feature proposals build on these: **Coverage Receipt** (OPP-01, OPP-02), **Reliable Dependents** (OPP-04) and **Approval Brief** (OPP-03). The [PRD](../prd/Product_Requirements_Document.md) develops Coverage Receipt.

## 10. Overall assessment

| Aspect | Assessment |
| --- | --- |
| First run and trust | Strong. Fast, unblocked, and honest about data |
| Answer quality, with a capable agent | Strong in my tests. Every final answer was right, because the agent checked the source files itself |
| Code0's own tools | Weak in my tests. Wrong zeros, a short route list and a thin graph, all without warning |
| Transparency | Mixed. The data exists (O-052, O-055), and the sharing notice is clear. Raw tool replies can be opened from collapsed chat steps (O-075). Otherwise, coverage reaches the person only when the agent decides to pass it on |
| Planning | Strong plan content. Weak approval screen |
| Discoverability | Mixed. Key views are a click away from where a new user looks |

**How far these findings go.** One repository, one Windows computer, one tester, and my own Claude Code set-up loaded inside Code0. The cause of the wrong zero is unknown. Antigravity and the space in my folder path are ruled out (O-058, O-066). Windows is not.

## 11. Conclusion

Code0's design is sound. The split between context and agent is clear, its plans are careful, and its privacy notice is explicit. In my tests, the weak point was not the answers people read. It was the tools underneath, which returned incomplete results without saying so. A capable agent compensated every time, but Code0 is meant to work with several agents, and the protection should not depend on one of them.

Code0 already records most of what it would need to be honest about coverage, and some of it can already be opened from the chat (O-075). Frigga's other product, Vörr, already shows coverage to its users (E-017). **Making that information consistent, accurate and visible by default would protect the decisions Code0 exists for: whether a change is safe, and whether a plan can be approved.**

## AI assistance disclosure

Claude Code assisted with repository analysis, supporting verification scripts, research organisation, and document drafting. ChatGPT assisted with critical review of product findings and documents, and drafting of learning-reflection text.

I personally conducted the Code0 product exploration, reviewed the findings and supporting evidence, made the product decisions, and take responsibility for the final submission.
