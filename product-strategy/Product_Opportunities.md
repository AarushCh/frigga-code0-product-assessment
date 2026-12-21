# Code0 Improvement Opportunities

Assessment item S3. Prepared 21 December 2026 for the Frigga Cloud Labs Product Management Internship.

This document lists 13 improvement opportunities for Code0 (CodeZero) 2.3.5 and ranks them by user impact and technical feasibility. Each one comes from something seen in hands-on testing or stated in Frigga's own documents. The IDs in brackets (O-, E-, D-) point to rows in the [Evidence Register](../evidence/Evidence_Register.md). Every one of those rows says where the evidence came from and what it does not show.

## How the evidence was gathered

- **Repository:** [fastapi/full-stack-fastapi-template](https://github.com/fastapi/full-stack-fastapi-template) at commit `1924503`. It has a FastAPI backend, a React frontend, 23 API routes and a database.
- **Answer key:** correct answers were worked out from the source code before Code0 was asked, and graph links were counted with a second script afterwards. So each Code0 result could be marked right or wrong, not just judged by feel.
- **Runs:** the same questions were asked with no index and then with the repository indexed. They were asked in Antigravity and in VS Code, and in two folder locations. Every run was in a new chat. From the second X3 run onwards, note-passing between chats was switched off.
- **Limits:** one person, one small repository, one Windows computer, over two days. No Code0 users were interviewed, and no usage data was available. The scores below are therefore our judgement. They are not product analytics.

## The pattern behind most opportunities

Code0 gives the coding agent a map: references, routes, imports, an index. **The final answers in our tests were correct every time.** The agent read the files itself whenever Code0's map came back empty or thin (O-021, O-032, O-051, O-057, O-066).

The map itself, however, was often incomplete **without saying so**:

- Reference search returned 0 for functions that are used, in all 7 calls we made (O-066). This is our experiments' result, not a rate for Code0 users.
- The route list missed 5 of 23 routes, all administrator-only (O-048, O-049).
- The graph shows 111 of 318 real import links. It says nothing imports `crud.py`, although three files do (O-062, O-064).

A strong agent covers these gaps today. But in each case the person was told less than Code0 knew. Yet Frigga's guides point users to these views before risky changes (E-034), and ask users to check coverage themselves (E-016, E-019).

Code0 cannot make the agent smarter (E-009). It **can** make what it hands over correct, and honest about its gaps. Most of the opportunities below follow from this.

## Scoring

Each opportunity is scored from 1 (low) to 5 (high). The scores are our judgement from the evidence, not measured data.

| Score | Meaning |
| --- | --- |
| **Impact** | How much it changes a decision or saves a mistake. 5 = prevents a wrong change or a wrong approval |
| **Frequency** | How often a user meets the problem. 5 = most sessions; 1 = rarely |
| **Reach** | Share of Code0 users affected. 5 = nearly everyone; 1 = a narrow group |
| **Feasibility** | How achievable it is with what Code0 already has. 5 = small change to existing parts. Code0's internal code was not inspected, so this is judged from its visible behaviour and documents |
| **Confidence** | Strength of the evidence. 5 = repeated and checked against the source; 2 = documented only or seen once; 1 = a guess |
| **Effort** | Judged separately: **S** = days, **M** = one to two weeks, **L** = more. Rough guesses for a small team |

**Value** is the average of Impact, Frequency and Reach.

**Priority classes:**

- **High:** Value of at least 4, Feasibility of at least 4, and Confidence of at least 4.
- **Medium:** Value of at least 3, and Confidence of at least 3.
- **Low:** everything else.
- **Validate first:** Confidence of 2 or less, whatever the other scores. Collect the evidence before building.

## Prioritisation table

| ID | Opportunity | Impact | Freq. | Reach | Value | Feas. | Conf. | Effort | Priority |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | :---: | --- |
| OPP-01 | Never return a bare zero | 5 | 5 | 4 | 4.7 | 4 | 5 | S–M | **High** |
| OPP-02 | Show people what each answer was based on | 4 | 5 | 5 | 4.7 | 4 | 4 | M | **High** |
| OPP-03 | Approval screen shows the plan's basis and cautions | 5 | 3 | 4 | 4.0 | 4 | 4 | M | **High** |
| OPP-04 | A dependency graph you can rely on before a refactor | 4 | 4 | 4 | 4.0 | 4 | 5 | M–L | **High** |
| OPP-05 | Complete route list, with unread routes reported | 4 | 3 | 3 | 3.3 | 5 | 4 | S | Medium |
| OPP-06 | Say what the token figure for a turn counts | 2 | 5 | 4 | 3.7 | 4 | 4 | S | Medium |
| OPP-07 | Index health: what was left out and why | 3 | 3 | 4 | 3.3 | 4 | 3 | M | Medium |
| OPP-08 | A first-run path to a useful index | 3 | 2 | 5 | 3.3 | 5 | 3 | S | Medium |
| OPP-09 | One trust page that settles Frigga's own contradictions | 3 | 2 | 4 | 3.0 | 5 | 5 | S | Medium |
| OPP-10 | Agent notes that expire when the code changes | 3 | 2 | 3 | 2.7 | 3 | 3 | M | Low |
| OPP-11 | Tasks panel tied to its own chat | 3 | 2 | 3 | 2.7 | 5 | 2 | S | Validate first |
| OPP-12 | Ask before trusting skills that come with a repository | 4 | 1 | 2 | 2.3 | 4 | 2 | M | Validate first |
| OPP-13 | Give the documented impact workflow one entry point | 3 | 2 | 4 | 3.0 | 4 | 3 | S–M | Medium |

## Impact against feasibility

Value is on the vertical axis and feasibility on the horizontal axis. The upper right is the place to start.

```text
 Value
  4.5+ |                         OPP-01  OPP-02
       |
  4.0  |                         OPP-03  OPP-04
       |
  3.5  |                         OPP-06
       |                         OPP-07           OPP-05  OPP-08
  3.0  |                         OPP-13           OPP-09
       |          OPP-10                           OPP-11*
  2.5  |                         OPP-12*
       +----------------------------------------------------------
                  3              4                 5       Feasibility
 * Validate first: evidence too thin to build on yet
```

## The opportunities

### OPP-01. Never return a bare zero

| Field | Detail |
| --- | --- |
| Problem | Code0's reference search returned `"count": 0` for functions that are used, in every call we made in our experiments: 7 of 7, for two functions, on one Windows computer. This happened before and after indexing, in two editors and in two folders (O-022, O-028, O-033, O-047, O-054, O-058, O-066). Plain text search did the same once (O-033). The reply gave no hint that it might be wrong, and named "this machine's checkout" as its source. The chat's step label still read "Found uses of `create_user`" (O-036). |
| Target user | Every developer who asks "who uses this?" before a change, and every agent that acts on the answer |
| Current workflow | The agent sees the zero, distrusts it and searches the files itself (O-029, O-051, O-066). This worked every time with Claude Code. Nothing in Code0 makes it happen; it depends on the agent. Frigga's guide tells users to ask what was searched before accepting "nothing calls this" (E-016). |
| Evidence | O-022, O-028, O-033, O-036, O-047, O-054, O-058, O-066, O-075. Code0 matches references by name (E-013), so a 0 for a name that appears in the files is a contradiction that is cheap to detect. |
| Proposed improvement | (1) Before returning 0, check the searched files for the name as plain text. If the text appears but no reference was found, return "possibly incomplete", with the number of text matches, instead of 0. (2) Make the chat label follow the result: "No uses found (possibly incomplete)", not "Found uses of". (3) Separately, find and fix the cause of the wrong zero. |
| How it works | The tool already reads the local checkout (O-056). A fast text count over the same files is the fallback check. The reply gains a declared scope and a `status` field (`no_known_gaps`, `possibly_incomplete`, `not_searched`, `failed`), next to the existing `notSearched` field (O-055). |
| User benefit | A wrong "nothing uses this" can lead to deleting or changing code that is in use. The check turns a silent failure into a visible one, whichever agent is used. |
| Technical feasibility | 4. A text count is simple, and the reply format already carries notes and sources (O-022). The root cause is unknown: it is not Antigravity and not the space in the folder path (O-058, O-066). Windows is still possible. |
| Dependencies | Access to the same local checkout the search used. The chat's step labels. |
| Risks | Text matches include comments and same-named functions (E-013). The notice must say "possibly incomplete", not show text matches as references. The extra check adds a little time to each search. |
| Effort | S for the guard and label; M if the root cause is deep |
| Priority | **High.** It is the most repeated finding, and the fix is small |

### OPP-02. Show people what each answer was based on

| Field | Detail |
| --- | --- |
| Problem | Code0 knows what it searched: the repository, commit, index status and last error (O-052, E-015). On one path it even tells the agent what was **not** searched (O-055). The person can open the raw reply of each search by expanding its collapsed step in the chat, which shows the count and source (O-075). But that is hidden by default, it is raw data, and the label above it can contradict it (O-036). Otherwise the person learns what was searched only if the agent decides to pass it on, and that varied from chat to chat. One answer said plainly that nothing was indexed (O-034). Another implied the repository was indexed when it was not (O-035). Others said what was searched only after being asked (O-024, O-025). Vörr, Frigga's other product, already shows coverage to its users (E-017). |
| Target user | Developers who rely on a "no" answer: "nothing else calls this", "no other service uses this route". Also leads who check an answer before approving work |
| Current workflow | The user asks a follow-up question: "what did you search?" Frigga's guide recommends exactly this (E-016). It worked when we asked (O-025), but it relies on the user knowing to ask. |
| Evidence | O-023, O-024, O-025, O-034, O-035, O-052, O-055, O-057, E-015, E-016, E-017. Code0's own diary noted that this user kept asking which commit and blind spots applied, and told the agent to "state the searched commit and blind spots up front" (O-060). That is the agent's inference, not a user quote. |
| Proposed improvement | Under every answer that used Code0's tools, show a short coverage line produced by Code0 itself, not written by the agent. For example: "Searched: full-stack-fastapi-template at 1924503 (indexed 2 min ago). Not searched: 0 repositories. 1 search possibly incomplete." It expands to show each tool call and its status. |
| How it works | Code0 already records the data (O-052). The chat collects each tool reply's repository, commit, status and `notSearched` list during the turn, then renders them in one line. The data comes from Code0, so it does not depend on the agent's wording. |
| User benefit | The user can judge an answer in two seconds, without asking. Answers stop differing in openness from one chat to the next. |
| Technical feasibility | 4. The data and part of the format exist. The work is collecting it per turn and showing it consistently. |
| Dependencies | OPP-01's status field, so that "possibly incomplete" can be shown. |
| Risks | Notice fatigue if the line is long or always alarming. It must stay one quiet line when everything is complete. |
| Effort | M |
| Priority | **High.** This is the subject of the PRD |

### OPP-03. Approval screen shows the plan's basis and cautions

| Field | Detail |
| --- | --- |
| Problem | Approval is Code0's main safety control. After it, edits inside the plan's repositories go ahead without asking (E-021). Yet the approval screen did not say that the plan was made with **nothing indexed** (O-008, O-018). Code0's own check replied "Plan submitted. No issues found." in the same state (O-016). Two cautions written in the full plan were left off the summary. The summary instead said the checks "prove nothing was missed" (O-019). |
| Target user | The person who presses Approve. This may be the developer, or a lead reviewing someone else's request |
| Current workflow | The approver must open the collapsed full plan and the technical "Started work" row to find these facts (O-008, O-018). Frigga also tells users to compare the plan with the affected code themselves (E-019). |
| Evidence | O-008, O-016, O-017, O-018, O-019, E-018, E-019, E-020, E-021. In fairness, the plan in our test was complete and correct (O-013), so this is about informed approval, not a wrong plan. |
| Proposed improvement | Add a "What this plan is based on" block above the Approve button. It shows the index state and commit for each repository, the searches that were incomplete or not run, and every caution from the plan text. If the basis is weak (not indexed, or the index is older than the working copy), show a warning and ask for one extra confirmation. |
| How it works | It uses the same coverage data as OPP-02, collected during planning. The plan's cautions are pulled from a required "Risks" section of the plan document. |
| User benefit | The approver sees what the plan rests on before giving the agent freedom to edit, which is the moment it matters most. |
| Technical feasibility | 4. The approval screen and the plan check already exist (O-016, O-018). |
| Dependencies | OPP-02's coverage data. A predictable plan format. |
| Risks | More friction at approval. The extra confirmation should appear only when the basis is weak. |
| Effort | M |
| Priority | **High.** Part of the PRD scope, as the second place the coverage data appears |

### OPP-04. A dependency graph you can rely on before a refactor

| Field | Detail |
| --- | --- |
| Problem | Frigga tells users to check the graph's incoming imports before splitting a module (E-034). In our repository the graph showed 111 of 318 real import links (O-062). Its panel for `crud.py` said "nothing here imports it", although three application files do (O-064). `routes/users.py` showed the same message, although `api/main.py` imports it (O-072). Those imports were credited to an empty `__init__.py` file instead (O-064). Frontend imports written with the `@/` shortcut, defined in `tsconfig.json`, appear not to be followed (O-063). The screen reported none of this; it did correctly report hidden files and missing service links (O-061). With the data layer on, the `user` and `item` tables were linked to one migration file only, and to none of the four application files that write rows (O-068), although the guide promises "the code that reads or writes them" (E-035). |
| Target user | Developers planning a refactor or a module split; new team members learning the structure |
| Current workflow | Trust the graph, or check imports by hand with search. Nothing on screen says which one is needed. |
| Evidence | O-061 to O-065, O-068, O-069, O-072, E-034, E-035. A script reproduces the graph's totals exactly (111 links, 77 files) when it ignores the two import styles, and Code0's own panels match 6 of the 7 predicted wrong links (O-064). |
| Proposed improvement | (1) Resolve `from package import name` in Python's own order (a package attribute or re-export first, then a submodule), and follow `tsconfig.json` path shortcuts. (2) Show a count of detected imports that could not be resolved on the graph and in each file's panel. (3) Replace "nothing here imports it" with "no resolved imports found (N unresolved in this repository)" while any remain. (4) Link tables to the application code that writes them through the ORM (for example `session.add`). In our test only one migration was linked; why is a hypothesis (O-068). (5) A "path" view: pick two files and see the chain of imports between them. Selecting a file already highlights its own links (`X4-5.png`), but the tester found the Files view hard to follow across several steps (O-069). |
| How it works | Both are standard rules. For Python, follow what `__init__.py` binds, then fall back to a submodule; anything else stays unresolved rather than guessed. For TypeScript, the `paths` setting maps `@/*` to `./src/*`. The count is the imports the indexer could not match to a file. |
| User benefit | The view Frigga recommends for safe refactors stops saying "safe to change" about files that are in use. |
| Technical feasibility | 4. Well-understood import rules. The indexer already parses both languages (E-012). |
| Dependencies | The indexer. A re-index of existing repositories after the fix. ORM detection per framework for (4). |
| Risks | Other ways of writing imports will remain. That is why the unresolved count matters as much as the fix. |
| Effort | M for (1) to (3); M–L with the data links and path view |
| Priority | **High.** Chosen as Feature Proposal 2 |

### OPP-05. Complete route list, with unread routes reported

| Field | Detail |
| --- | --- |
| Problem | Code0's route list returned 18 of the repository's 23 routes, as a plain count with no warning (O-048). The 5 missed routes are exactly those whose decorator arguments were split over several lines, and all 5 are administrator-only (O-049). The same reply named the framework "Express/Fastify", although the code is FastAPI, which Frigga lists as supported (O-050, E-033). |
| Target user | Developers onboarding to a service, and anyone reviewing the security of an API |
| Current workflow | The agent compared the list with the files and corrected it (O-051). A user reading the list directly would not know it was short. |
| Evidence | O-048, O-049, O-050, O-051, E-033 |
| Proposed improvement | Read decorators whose arguments span several lines. Report decorators that look like routes but could not be read: "5 possible routes not read". Fix the framework label. |
| How it works | Parse the whole decorator call, not just one line. Count `@router.<method>(` patterns, and report any that did not produce a route. |
| User benefit | Administrator routes are the ones a security review most needs to see. |
| Technical feasibility | 5. A parser change and a count. |
| Dependencies | Route extraction in the indexer |
| Risks | Small. Each framework needs its own pattern. |
| Effort | S |
| Priority | Medium. Feasibility is high, but it was seen in one repository. It folds naturally into OPP-01 and OPP-02 as one more "possibly incomplete" source |

### OPP-06. Say what the token figure for a turn counts

| Field | Detail |
| --- | --- |
| Problem | The token figure under each reply does not say what it counts, and it does not match the agent's own session record. What each figure measures is not established, so this is not evidence that billable usage is under-reported. One greeting showed 144 tokens, equal to the record's input and output tokens; the session record also shows 79,486 tokens written to the cache (O-005). A planning turn showed 8.5k; the record shows 148,735 tokens written to the cache and over 1.1 million read from it (O-011). The first turn of a chat also showed about 1.2k more than the record's input and output (O-038). |
| Target user | Developers on their own subscriptions, and admins who see token use per person (E-026) |
| Current workflow | Check the agent's own records or bills. |
| Evidence | O-005, O-011, O-031, O-038. Some of the cached input came from the tester's own Claude Code set-up (O-006), so the share due to Code0 was not measured. |
| Proposed improvement | State what the figure includes. Where the agent reports them, offer a breakdown on hover: input, output, cache written, cache read. Label it "tokens", not cost, because cached tokens are priced differently. |
| How it works | Code0 already shows a figure for each turn. Claude Code's own session record holds the cache fields (O-005), so the data exists on the machine. |
| User benefit | People can understand the real size of a turn and compare it with Frigga's "40% less tokens" claim (E-030). |
| Technical feasibility | 4 |
| Dependencies | Each supported agent must report cache tokens. |
| Risks | Larger numbers may alarm users. That is a reason to explain them, not to hide them. |
| Effort | S |
| Priority | Medium |

### OPP-07. Index health: what was left out and why

| Field | Detail |
| --- | --- |
| Problem | Several limits are applied silently. The index reported 220 files out of 253 tracked files, with no list of what was skipped (O-043, O-044). Test files are left out of the graph without a note (O-065). Repository discovery "stopped early — read 4000 directories", but this appeared only in the output log (O-067, also in a public issue, E-027). The team graph has a capacity limit that is not stated (E-029). The one status that does say "not indexed" was cut off at the sidebar's default width (O-040). |
| Target user | Anyone deciding how far to trust the map; admins setting up a team |
| Current workflow | Read the output log, or notice the gaps by chance. |
| Evidence | O-040, O-043, O-044, O-065, O-067, E-027, E-029 |
| Proposed improvement | An "Index health" section in the Files view for each repository: files indexed and skipped (with reasons, such as size, type or ignore rules), imports and routes unresolved (from OPP-04 and OPP-05), discovery limits hit, and the date and commit. Make the status line wrap instead of being cut off. |
| How it works | Gather the counts the indexer and discovery already compute, and show them in one place. |
| User benefit | Gaps become visible before they matter. |
| Technical feasibility | 4 |
| Dependencies | OPP-04 and OPP-05 for the unresolved counts |
| Risks | Too much detail for new users. Keep it collapsed by default. |
| Effort | M |
| Priority | Medium |

### OPP-08. A first-run path to a useful index

| Field | Detail |
| --- | --- |
| Problem | With no repository connected, the chat still said "Ask about this repo…" (O-004). After about 30 minutes and several chats, the tester could not find where to add a repository. It is in a separate Files view, behind its own icon (O-039). Answers were given, and a plan was made, with nothing indexed, and this was not said plainly (O-008). |
| Target user | New users in their first session: the moment Code0 is judged |
| Current workflow | Find the Files view by exploring, or read the README. |
| Evidence | O-004, O-008, O-039, O-040. Once found, adding a repository was quick and clear: about three seconds to index, a clear notice about what is shared, and no seat step (O-042, O-043, O-045). |
| Proposed improvement | When the open folder is not indexed, show one banner in the chat: "This repository isn't indexed yet. Answers will rely on reading files. [Index it]". The button runs the existing add flow, including its sharing notice. |
| How it works | Uses the same status the Files view already shows (O-040). |
| User benefit | New users reach the indexed experience in the first minute instead of by chance. |
| Technical feasibility | 5 |
| Dependencies | None |
| Risks | It must not push sharing without the existing notice (O-042). |
| Effort | S |
| Priority | Medium. Seen with one user only; five first-run sessions would confirm it |

### OPP-09. One trust page that settles Frigga's own contradictions

| Field | Detail |
| --- | --- |
| Problem | Frigga's documents disagree on topics a security reviewer would check (D1 to D7). Examples: whether Code0 makes commits (D1), whether "your code never leaves your machine" when files the agent reads go to the model provider (D5), which branch is indexed (D6), and what gets indexed (D7). Admins can see each person's prompts, but the README's privacy section does not mention this (E-026). |
| Target user | Security reviewers and buyers at companies evaluating Code0; careful developers |
| Current workflow | Read several pages and reconcile them by hand. |
| Evidence | D1 to D7, E-026, E-030 |
| Proposed improvement | One dated "What leaves your machine and who can see it" page, linked from the sharing notice. It states each fact once and replaces the conflicting lines elsewhere. |
| How it works | A documentation change. No product change. |
| User benefit | Shortens security review. Removes doubts that slow adoption at careful companies. |
| Technical feasibility | 5 |
| Dependencies | Agreement within Frigga on the correct answer to each point |
| Risks | None significant |
| Effort | S |
| Priority | Medium. A quick win |

### OPP-10. Agent notes that expire when the code changes

| Field | Detail |
| --- | --- |
| Problem | Code0's agent writes diary notes by itself after chats close (O-046). One note said "nothing is indexed", which became untrue about a minute later (O-046). Another said not to trust reference search in this repository (O-027), which future chats would read as a rule. The user is not shown these notes as they are written. |
| Target user | Regular users whose repositories change |
| Current workflow | Notes persist until someone edits the diary file. |
| Evidence | O-020, O-027, O-046, O-060 |
| Proposed improvement | Store the commit and index state with each note. Mark notes as out of date when either changes. Show "1 note saved" in the chat, with a link to review it. |
| How it works | Add the commit and index state to each note. Compare them when notes are loaded. |
| User benefit | Avoids the agent following stale advice. |
| Technical feasibility | 3 |
| Dependencies | The diary format |
| Risks | Expiring notes too eagerly loses useful memory |
| Effort | M |
| Priority | Low. The effect on later chats was not tested, because the notes were moved out of the way during testing |

### OPP-11. Tasks panel tied to its own chat

| Field | Detail |
| --- | --- |
| Problem | The Tasks panel stayed on an earlier rename plan, with an active "Approve plan" button, while an unrelated chat was open (O-030). It was still there the next day, beside the Graph view (O-073). |
| Target user | Anyone running more than one chat |
| Current workflow | The panel names the plan, so a careful user can tell. |
| Evidence | O-030, O-073: seen twice, a day apart |
| Proposed improvement | Show the plan's chat next to the Approve button, or follow the open chat. |
| How it works | Interface change |
| User benefit | Avoids approving the wrong plan |
| Technical feasibility | 5 |
| Dependencies | None |
| Risks | Keeping unapproved plans open may be intended. The panel does name the plan, and says the agent cannot approve it itself (O-073) |
| Effort | S |
| Priority | Validate first: repeat with two open plans |

### OPP-12. Ask before trusting skills that come with a repository

| Field | Detail |
| --- | --- |
| Problem | Code0's agents load skills from a repository's `.agents/skills` folder (E-024). A cloned repository could therefore give the agent instructions. The documents do not say whether the user is asked first. |
| Target user | Developers who clone unfamiliar repositories |
| Current workflow | Not tested (experiment X8 was not run) |
| Evidence | E-024 only. Documented, not observed |
| Proposed improvement | On first use of a repository's skills, list them and ask the user to allow them. Remember the choice for that commit. |
| How it works | A check when skills are loaded |
| User benefit | Closes a route for unwanted instructions |
| Technical feasibility | 4 |
| Dependencies | Skill loading |
| Risks | May already exist |
| Effort | M |
| Priority | Validate first: test with a harmless skill in a throwaway copy |

### OPP-13. Give the documented impact workflow one entry point

| Field | Detail |
| --- | --- |
| Problem | The product page lists "Impact Analysis" as one of seven headline features (E-031). The documentation describes impact as a **workflow** across three places: ask Chat, inspect inferred edges in the Graph with Verify, then ask Vörr (E-036). That workflow exists and is documented. **What is not established** is whether Code0 2.3.5 has a dedicated entry point for it. A Command Palette search for "impact" found no command (O-070). The graph's file panel has no impact action, and graph nodes have no right-click menu (O-071). Nor did the editor's file right-click menu (O-074). So **no dedicated entry point was found in the places tested**, all in Antigravity IDE. These are negative searches: they do not show that impact analysis is absent from Code0, because the documented workflow exists. The absence of that exact label is not, on its own, a gap. |
| Target user | Developers judging the effect of a change: the job Code0 is sold for |
| Current workflow | Follow the guide: type an impact question in Chat, then switch to the Graph to check edges. The single-repository parts of this were tested. They gave correct final answers (O-021, O-032), but their inputs had gaps: a wrong zero from reference search (O-066), missing dependents in the graph (O-064) and missing data writers (O-068). Cross-repository edges were not tested. |
| Evidence | E-031, E-036, O-064, O-066, O-068, O-070, O-071, O-074 |
| Proposed improvement | Add "Check impact" to a file's or symbol's right-click menu and to the graph panel. It runs the documented steps and returns one list of consumers. Each row would carry its evidence and confidence, plus the coverage line from OPP-02. If an entry point exists somewhere we did not look, such as in VS Code, the opportunity shrinks to naming it the same way on the product page and in the docs. |
| How it works | It chains tools that already exist. No new analysis is needed. |
| User benefit | One action instead of a multi-step recipe. The result shows its own gaps. |
| Technical feasibility | 4 |
| Dependencies | OPP-01, OPP-02 and OPP-04, so that the combined list is trustworthy |
| Risks | It may duplicate an entry point we did not find. Combining the results makes their gaps harder to see unless OPP-02 is in place |
| Effort | S if naming only; M for an entry point |
| Priority | Medium. Confidence rose from 2 to 3 once the Command Palette, the graph panel and the file menu were all checked (O-070, O-071, O-074). It is not higher because VS Code was not checked, and because the value depends on Proposals 1 and 2: one entry point over gapped results would hide the gaps |

## Top opportunities and how they were chosen

**Selected for the three feature proposals:**

1. **Coverage you can see: OPP-01 and OPP-02 together.** This becomes Feature Proposal 1 and the PRD. OPP-01 is a guard inside the search tools; OPP-02 is how its result reaches people. Neither is enough alone: a guard nobody sees protects only the agent, and a coverage line fed by wrong zeros misleads. It has the strongest evidence (7 of 7), builds on what Code0 already records (O-052, O-055), and matches a pattern Frigga already uses in Vörr (E-017).
2. **A graph you can rely on: OPP-04, with the import parts of OPP-07.** Feature Proposal 2. It is a different surface and team from the search tools, and the evidence is exact (O-064).
3. **Informed approval: OPP-03.** Feature Proposal 3. Approval is the moment that releases the agent to edit (E-021). It reuses Proposal 1's data at that moment.

**Why the others wait:**

- **OPP-05** is high in feasibility and is folded into Proposal 1 as one more source of "possibly incomplete".
- **OPP-06, OPP-08 and OPP-09** are quick wins worth doing, but none prevents a wrong change.
- **OPP-07** shares its core with Proposal 2.
- **OPP-10** is Low: the effect of stale notes on later chats was not tested.
- **OPP-11 and OPP-12** need evidence first. Each one names the test that would settle it.
- **OPP-13** is Medium, but comes after Proposals 1 and 2. A single "Check impact" entry point is only as good as the search and graph results behind it.

**Considered and rejected:**

- **A plan that lists affected code it missed.** This was our first idea. It was rejected because the plan in our test missed nothing (O-013).
- **Faster answers.** The index gave no speed benefit on our small repository (O-053), but one small repository says nothing about large ones. There is no evidence of a problem to solve here.
