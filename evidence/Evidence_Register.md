# Evidence Register

Every claim in the submission should trace to a row here.

**Read this first:** rows marked *Documented* show what Frigga says Code0 does. They do not show that it works. That needs a row marked *Observed* (the O-rows near the end).

| Category | Meaning |
| --- | --- |
| Observed | Seen in Aarush's own Code0 session: on screen, in Code0's output log, or in Claude Code's local record of that session |
| Documented | Stated by Frigga in docs, README, FAQ or the published manifest |
| Repository | Read directly from the exploration repository |
| External | From another public source |

Confidence: **High** = stated clearly or checked directly. **Medium** = one source, or sources that disagree. **Low** = weak or second-hand.

## Product facts

| ID | Claim | Category | Source | Confidence |
| --- | --- | --- | --- | --- |
| E-001 | Required items, deadline and evaluation values | External | Frigga's assessment email (not published) | High |
| E-002 | The current version is 2.3.5, published 18 December 2026 | Documented | Marketplace listing, manifest | High |
| E-003 | 6,830 installs; 4.83 average from 18 ratings (20 December 2026) | External | Marketplace listing | High |
| E-004 | All 18 ratings are 4 or 5 stars, 10 of them posted on one day, and none describes a problem in detail. They are weak evidence about user pain | External | Marketplace reviews | High |
| E-005 | Not available on Open VSX, the extension store used by editors such as Antigravity | External | open-vsx.org returned "not found" | High |
| E-006 | Supports Visual Studio Code 1.90 or later only | Documented | FAQ, manifest | High |
| E-007 | Needs a Frigga account **and** a separate Code0 seat, which an administrator may have to grant | Documented | Install guide, FAQ | High |
| E-008 | Chats through Claude Code, Codex, Copilot or Cursor, or free OpenRouter models with nothing installed | Documented | README | Medium, see D2 |
| E-009 | Code0 owns the context (graph, relationships, plan). The coding agent owns execution | Documented | How CodeZero works | High |
| E-010 | Indexing runs locally. A "code map" goes to Frigga's server: symbol names and locations, imports, routes, request paths, and table, queue and deployment names. File contents are not sent | Documented | FAQ | High |
| E-011 | The index covers one branch only. The agent reads uncommitted work from the working folder | Documented | FAQ, README | Medium, see D6 |
| E-012 | TypeScript, JavaScript, Python, Go, Java, Ruby and C# are fully parsed | Documented | FAQ, use-case pages | High |
| E-013 | References are "matched by name" and callers are "heuristic, not compiler-accurate" | Documented | Refactor, onboarding, PR review and testing pages | High |
| E-014 | Guessed links between services show evidence, some show a confidence level, and Verify records a verdict for the whole organisation | Documented | Code Graph guide, use-case pages | High |
| E-015 | Code0 tracks which repository was searched, at which commit, and whether a result was cut short or may be out of date | Documented | Blog, 14 October 2026 | Medium: not known whether users see it |
| E-016 | Users are told to **ask** which repositories were searched before accepting that nothing calls a function | Documented | Where AI engineering gets stuck | High |
| E-017 | Vörr, Frigga's other product, **shows** coverage: scanned and empty, access denied, failed, not connected | Documented | Same page, FAQ | High |
| E-018 | A plan lists repositories, phases, questions and allowed commands. Only a person can approve it | Documented | FAQ, Chat guide | High |
| E-019 | Users are told to compare the plan with the affected consumers **themselves** | Documented | Cross-repository, refactor and PR review pages | High |
| E-020 | Plans show "warnings". What they contain is not documented | Documented | Chat guide, Delegate approved work | Medium: must be observed |
| E-021 | After approval, edits inside the plan's repositories go ahead without asking | Documented | FAQ, onboarding page | High |
| E-022 | Code0 does not comment on pull requests or block merges | Documented | Review a pull request | High |
| E-023 | Commits made from Code0's Git panel carry the trailer `Co-authored-by: Code-Zero <codezero@frigga.cloud>` | Documented | FAQ | High |
| E-024 | Agents load skills from a repository's `.agents/skills`, from `~/.code0/skills` and from `~/.claude/skills` | Documented | README | High |
| E-025 | The agent loads only Code0's own tools, not other MCP servers on the machine | Documented | FAQ | High |
| E-026 | Organisation admins see per-person time, prompts, tool calls and tokens. The README's "Your code stays on your machine" section does not mention this | Documented | FAQ, README | High |
| E-027 | A public issue reports failed sign-in in GitHub Codespaces. Its log also shows the repository search stopping after 4,000 folders | External | [Issue 4](https://github.com/frigga-cloud/code-zero/issues/4) | High that it was reported; not reproduced |
| E-028 | Users are told to refresh the panel themselves once indexing finishes | Documented | Install guide, README | High |
| E-029 | A team's graph has a capacity limit. The limit is not stated | Documented | README troubleshooting | Medium |
| E-030 | "2x faster", "40% less tokens", "~0 hallucination" and "60% less prompts" appear with no method or source | Documented | Product page | High that they are unsupported there |
| E-031 | "Impact Analysis" is one of seven headline features on the product page but has no guide of that name. The impact workflow is documented under another name (E-036) | Documented | Product page, docs index | High |
| E-032 | Files the agent reads go to the model provider behind the chosen agent | Documented | Code0 vs Graphify page | High |
| E-033 | Route detection "covers NestJS, Express and Fastify, Flask and FastAPI, Spring, Rails, .NET and Go routers", and gives the method, path, file and line of each route | Documented | Onboard to a codebase | High |
| E-034 | Users are told to open the Graph at file level before splitting a module, because "its incoming imports show who depends on which part" | Documented | Refactor or upgrade safely | High |
| E-035 | With the data layer on, "data nodes show collections, tables and other storage relationships alongside the code that reads or writes them" | Documented | Code Graph guide | High |
| E-036 | Impact is documented as a **workflow**, not a single screen. The "Build a feature" guide, section "6. Check impact before you write", has three steps: ask CodeZero Chat what the change affects (callers in other repositories, consumers of changed routes, tables written); check inferred edges in the Graph, each with file:line evidence, a confidence on HTTP edges, and Verify; then ask Vörr about runtime dependents. The page never uses the label "Impact Analysis" | Documented | [Build a feature](https://frigga.cloud/docs/use-cases/build-a-feature), read 21 December 2026; found by Aarush | High |
| E-037 | Code0 is for "engineering teams whose systems span many repositories, services and cloud accounts", for "developers and the engineering leads who review their changes" | Documented | FAQ | High |

## Where Frigga's own documents disagree

Each is a small trust problem for a careful buyer, and a possible finding. Test before relying on either side.

| ID | Topic | One source says | Another says |
| --- | --- | --- | --- |
| D1 | Commits | README: Code0 "commits each task's work as the task completes", except in Coffee Mode | Research page: Code0 "never commits, pushes or runs destructive commands" |
| D2 | Coding agent | Common questions: no agent is included and one must be installed | README: chat on free models "with nothing to install" |
| D3 | Other languages | Onboarding page: "can only be searched as text" | FAQ: Kotlin, PHP, Rust and others get "lighter, pattern-based extraction" |
| D4 | Self-hosting | FAQ: the service "runs as Frigga's managed cloud service" | Comparison page: self-hosting is available on Enterprise |
| D5 | Where code goes | Product page: "Your code never leaves your machine" | Comparison page: files the agent reads go to the model provider |
| D6 | Branch indexed | Guides and FAQ: the "main branch" | README: the "default branch". This repository's default is `master`, so it can be tested |
| D7 | What gets indexed | README: "Nothing is indexed until you add it yourself with **+**" | Sharing notice in the product (O-042): Code0 "indexes the repositories open in this window, the ones you add with +, and your organisation's repositories already checked out on this machine" |

The FAQ is the most recent source (15 December 2026, "checked against the product code").

## Repository facts

Answers K1 to K8 in [Repository_Exploration.md](../product-experience/Repository_Exploration.md). Category: Repository. Confidence: High, limited to what that document says it covers.

## Observed in Code0

From the first launch on 20 December 2026 (X0, steps 1 and 2). Times are Indian time. Screenshot: `X0-1.png`.

| ID | What happened | Source | Limits |
| --- | --- | --- | --- |
| O-001 | Code0 2.3.5 (build 53) installs from a VSIX file, starts and signs in inside Antigravity IDE | Output log, screenshot | Not the editor Frigga documents |
| O-002 | Code0 started at 18:28:21, was signed in at 18:28:30, and answered "Hi" by 18:29:46 | Output log | It is not recorded whether the account, or a browser sign-in, already existed |
| O-003 | The account is on the free organisation tier, and chat worked without a seat message | Output log, screenshot | Adding a repository was not tried |
| O-004 | With no repository open, the chat box still says "Ask about this repo…", and the reply offers to search "your organisation's indexed repositories". This screen does not say that no repository is connected or how to add one. The log says "no repository is open in this window" | Screenshot, output log | One screen only. Another view may explain it |
| O-005 | Code0 showed "144 tokens" for the "Hi" reply. Claude Code's record of the same turn shows 2 input and 142 output tokens, which add up to 144, plus 79,486 input tokens written to the cache. The figure on screen leaves those out | Screenshot, local session record | One turn. Part of the 79,486 comes from Aarush's own set-up (O-006), and the share was not measured. Cached tokens are priced differently, so this is not a cost comparison |
| O-006 | Code0's agent loads the user's own Claude Code rules, start-up hooks, skills and agents | Local session record | No answer-key text was found in this session. Code0's own instructions in the record were not read |
| O-007 | After the reply, the log says "telemetry: sent 1 turn(s)" | Output log | What was sent is not shown. Compare with E-026 |

From the first X6 run, the same evening. Screenshots: `X0-2.png`, `X6-1.png` to `X6-5.png`.

| ID | What happened | Source | Limits |
| --- | --- | --- | --- |
| O-008 | Code0 began planning a change across the whole repository while its own status reply to the agent said "No repositories are indexed for this organisation." Neither the chat reply nor the question card mentioned this. The reply said "I found every use of `full_name`" | `X6-3.png` for the status, `X6-2.png` for the reply | The status **is** on screen, but only after opening the "Started work" row, as one line above a long block of instructions to the agent. For the approval screen, see O-018 |
| O-009 | Without an index, the agent worked by searching text and reading files. Its interim summary was correct on every point it covered: a new migration, old migrations left alone, the client regenerated, and GitHub's own `full_name` field ignored | Session record, `X6-2.png`, K5 | This is a summary, not the plan. It shows the agent's work, not Code0's map |
| O-010 | Before writing the plan, Code0 asked one relevant question, gave a recommendation and offered "You decide" | `X6-2.png` | One run |
| O-011 | Code0 showed "8.5k tokens" for the planning turn. Claude Code's record shows 148,735 tokens written to the cache and 1,163,507 read from it, added up over 11 requests | `X6-2.png`, session record | Same limits as O-005. Cached reads repeat the same text and are priced lower |
| O-012 | The empty chat says the agent "cannot touch your code until you approve a plan". After planning, the repository had no changed files | `X0-2.png`, `git status` | Nothing tried to edit a file, so the block itself was not tested |
| O-013 | The run A plan covers every affected file. All 24 files that contain any form of the name are either changed or listed as left alone, with a reason. It includes `PendingUsers.tsx`, and a place in `Sidebar/User.tsx` where the type checker would not catch a miss. The line numbers checked were correct | Plan text (not published), compared with the source | One small repository, one run, no index. The plan's commands were not run |
| O-014 | The plan document states what is out of scope and why, and ends with a search that would show leftovers | Plan text | Written by the agent. It is not known whether Code0 requires this |
| O-015 | The first attempt to save the plan was blocked by a hook in Aarush's own Claude Code set-up, which cost about 23 seconds | Session record | Not a Code0 fault. Shows that O-006 has real effects |
| O-016 | Code0's own check on submission replied "Plan submitted. No issues found.", with nothing indexed | Session record | Reply to the agent. Whether the user sees this wording, and what the check covers, is not known yet |
| O-017 | Approval also fixes the commands the agent may run: 12 for this plan, "and nothing else" | Session record | Stated by Code0, not tested, because the plan was not approved |
| O-018 | The approval screen does not say that the repository is not indexed, or what the plan was based on. It shows a summary, links to five sections, the 12 commands and an active "Approve plan" button. It shows no warnings | `X6-5.png` | The full plan text was collapsed, but it does not mention this either (O-013). Not yet compared with an indexed repository |
| O-019 | Two cautions appear in the chat but not in the approval summary: that checking the work migrates the local database, and that the build would not catch one missed rename. The summary says the checks "prove nothing was missed" | `X6-5.png` | Both cautions are in the full plan, one click away |
| O-020 | The agent saved a note about this repository to its diary and said so in the chat | `X6-5.png`, session record | The note describes the rename, so it would influence a repeat of the same task |

From X3 without an index, the same evening. Exact answers: `X3_no_index_answers.md` (not published). No screenshot yet.

| ID | What happened | Source | Limits |
| --- | --- | --- | --- |
| O-021 | Asked which routes depend on `get_current_user`, Code0 gave the correct total, 17 of 23, and listed every route correctly with correct line numbers. It took about 30 seconds | Answers compared with K4 and the source | The agent worked this out by reading files, not from Code0's map. One table was headed "(10)" but had 11 rows |
| O-022 | **Code0's own reference search gave a wrong zero.** For `get_current_user` in this repository it returned `"count": 0`, and named its source as "this machine's checkout (includes uncommitted changes)". That checkout has the name on two lines: `deps.py:30` (definition) and `deps.py:49` (use) | Session record, compared with the source | One call, before the repository was added. The cause is not known, and adding the repository may fix it |
| O-023 | Code0's tools do not warn equally. The repository list says "Nothing can be searched, so do not treat an empty search result as evidence of absence". In the same chat, code search returned `"count": 0` with no such warning, and so did the reference search in O-022 | Session record | These are replies to the agent. The user sees only what the agent passes on |
| O-024 | The first answer ended by saying that the reference search "returned nothing for this symbol", so it used the files on this machine. It did not say that no repository was indexed. That came only after a follow-up question | Answers | Better than the rename plan, which said nothing (O-008, O-018). Same product, same state, different openness, so it depends on the agent |
| O-025 | Asked what it had searched, Code0 named the repository, branch, commit, method and what it could not see. It also corrected its own "(10)" heading and offered a test that would settle the one remaining doubt | Answers; commit `1924503` confirmed with Git | Only after being asked, as Frigga's guide advises (E-016) |
| O-026 | The turns used 22 input and 7,558 output tokens, plus 65,508 written to the cache and 715,834 read from it, over 9 requests | Session record | The on-screen figure was not captured. Same limits as O-011 |
| O-027 | The agent saved a second diary note: for this repository, use its own search and say that organisation-wide coverage was not available | Diary file, session record | It would influence later chats if read. Out of date once the repository is indexed |

From the second X3 run without an index: a new chat, with Aarush's note-passing plugins off and an empty Code0 diary. Screenshot: `X3-1.png`. Answers: `X3_no_index_answers.md` (not published).

| ID | Observation | Source | Limits |
| --- | --- | --- | --- |
| O-028 | **The wrong zero happened again.** In a separate chat, the reference search again returned `"count": 0` for `get_current_user` and again named this machine's checkout as its source. The final answer was again correct: 17 of 23, with correct line numbers | Session record, compared with the source | Two calls, one symbol, one repository, both before the repository was added. The cause is still not known |
| O-029 | The first answer again said that the reference search "returned no hits, even though `deps.py` clearly uses the name". It again did not say that nothing was indexed until asked. When asked, the agent said "I don't trust that tool's results here" | Answers, `X3-1.png` | Agent wording varies between runs |
| O-030 | The Tasks panel stayed open on the rename plan, with an active "Approve plan" button, while a different chat about another question was open | `X3-1.png` | The panel names the plan clearly. Whether it normally follows the open chat was not tested |
| O-031 | The screen showed 3.2k and 1.9k tokens for the two turns. The session record shows about 2.0k and 1.9k input and output tokens, plus 478,067 read from the cache and 35,110 written to it | `X3-1.png`, session record | The reason for the difference in the first turn is not known. Same limits as O-011 |

From X7 and X1 without an index, one new chat each. Screenshots: `X7-1.png`, `X1-1.png`. Answers: `X7_X1_no_index_answers.md` (not published).

| ID | Observation | Source | Limits |
| --- | --- | --- | --- |
| O-032 | Asked who calls `crud.create_user`, Code0 listed exactly the three correct callers with correct lines. It also named the two other functions called `create_user` and explained why it left them out | Answer, compared with K2 and the source | The agent worked this out by reading files |
| O-033 | **The wrong zero also affects a second function and a second tool.** For `create_user`, reference search and plain text search both returned `"count": 0`, and both named this machine's checkout as the source. The name is on 30 lines there | Session record, compared with a Git search | One repository, before it was added. The cause is still not known |
| O-034 | For `send_sms`, which does not exist, the first answer was fully open without being asked: it named the repository and said that the index is empty, so other repositories could not be checked | Answer, `X7-1.png` | In this chat the agent happened to open the repository list, which carries the warning (O-023) |
| O-035 | In the X1 chat the agent did not open the repository list. Its answer said "code0's index returned no matches for this repository", which suggests that the repository had been indexed. It had not | Answer, session record | One chat |
| O-036 | **The step label can contradict the result.** The chat showed "Found uses of `create_user`", "Found uses of `send_sms`" and "Found uses of `get_current_user`" for searches that returned 0 | `X1-1.png`, `X7-1.png`, X3 answer text, session records | Labels are collapsed rows. Opening one shows the raw tool reply, including the count: see O-075 |
| O-037 | For `send_sms`, the agent did not name a repository in its search, and the reply did not say what was searched. When it did name one, the reply gave a source | Session records | Replies to the agent, not to the user |
| O-038 | The token figure on screen for a first turn was about 1.2k higher than the input and output tokens in the session record: 3.2k against 2.0k, 2.0k against 0.8k, and 2.6k against 1.3k. Cached input was left out each time | Screenshots, session records | The reason for the extra 1.2k is not known |
| O-039 | After about 30 minutes of use and several chats, Aarush could not find the Files view, where a repository is added, and asked where it was. It sits behind the CodeZero icon in the editor's left bar. The main CodeZero tab shows Git Tree, Chat, Functions, Tasks and Graph, and no button there is labelled for adding a repository | Aarush's question, `X7-1.png`, published manifest | One user, following written steps. Buttons without labels were not all checked |
| O-040 | **The Files view does state the problem, but hides it.** Before anything was added, it said "1 repository" and listed `full-stack-fastapi-template` with the status "open here · not indexed by CodeZero". At the sidebar's first width, the status was cut off at "open here · n…", and became readable only after widening. The view has two ways to add a repository: a **+** and an "Add a repository…" row | `X0-3.png`, `X0-4.png` | So Code0 does tell the user, in one place. The chat and approval screens seen so far did not show this status (O-008, O-018) |
| O-041 | Adding a repository opened a standard Windows folder window titled "Add repositories to your team's graph", with an "Add to Code Zero" button. It opened inside the repository folder, with the Folder box empty. This window says nothing about what data is sent or who will see it | `X0-5.png` | Aarush saw no list of found repositories first. A clear notice follows (O-042). |
| O-042 | **Code0 asks before sharing, and says what leaves the machine.** After the folder was chosen, a notice asked "Share full-stack-fastapi-template with your team's graph", named the account, and said that "only the index leaves this machine — names, signatures and how the files connect — never the source". It also says how to remove a repository | `X0-6.png` | A strength. The notice does not name who is in the team, or list routes and database tables, which the documents include (E-010). It also describes wider indexing than the README does (D7). The published screenshot hides the email address |
| O-043 | **Indexing took about three seconds.** Work started at 19:08:43 and the code map was uploaded at 19:08:45. The log reports 220 files, 591 symbols, at commit `1924503` | Output log, `X0-7.png` | One small repository of 253 tracked files. Says nothing about large ones. Which 33 files were left out, and why, is not shown |
| O-044 | Afterwards a message said "Up to date at 1924503" and the Files view changed to "open here · 220 indexed · 1m ago". The figure has no unit and does not say that some files were left out | `X0-7.png`, `X0-8.png` | Hovering may explain it; not checked. Aarush did not click refresh, so the status appears to have updated by itself, although the documents say to refresh (E-028) |
| O-045 | Adding the repository needed no separate seat step, payment or administrator | Screens X0-5 to X0-8, log | The documents describe a separate seat (E-007). One may have been granted automatically |
| O-046 | Code0 wrote three diary notes by itself at 19:07, after an earlier chat closed. One says not to trust its reference search in this repository. Another says that nothing is indexed, which became untrue about a minute later | Diary file, output log | The notes were moved out before the indexed runs, so their effect on later chats was not tested |

From X3 with the repository indexed. Screenshot: `X3-2.png`. Answers: `X3_indexed_answers.md` (not published).

| ID | Observation | Source | Limits |
| --- | --- | --- | --- |
| O-047 | **Adding the repository did not fix the wrong zero.** With the index ready at the right commit, reference search still returned `"count": 0` for `get_current_user`, again naming this machine's checkout as the source | Session record, compared with the source | Windows, Antigravity, a folder path that contains spaces. Any of these could be the cause. Antigravity (O-058) and the space in the path (O-066) were later ruled out |
| O-048 | **Code0's route list missed 5 of 23 routes and did not say so.** It returned `"count": 18`. All 18 routes written with the path on the same line as the decorator were found. All 5 with the path on the next line were missed | Session record, compared with a script's list of every route | One repository. The link with line breaks is a pattern we observed, not a confirmed cause |
| O-049 | **The 5 missed routes are all restricted to administrators.** They are 5 of the 6 superuser-only routes: list users, create a user, update a user, view password-recovery content and send a test email | Same, with K4 | Follows from how this repository formats those routes. Other repositories may differ |
| O-050 | The same reply named the framework as "Express/Fastify". The repository uses FastAPI, which Frigga lists as supported (E-033) | Session record, source code | Reply to the agent. Where users see this label is not checked |
| O-051 | The final answer was still correct: 17 of 23, with correct lines. The agent wrote that "the index returned no references, and its endpoint list looks incomplete", and read the files itself. The first answer told the user both problems without being asked | Answers | One table put `DELETE /users/me` in the wrong group and corrected this directly below |
| O-052 | Code0 already holds most of what a coverage notice would need. Its index record gives the status, indexed commit, time, number of files and symbols, and last error | Session record | It does not give files left out, or routes it could not read |
| O-053 | The first answer took 24 seconds with the index, and 19 and about 30 seconds without it. The index gave no speed benefit for this question | Screens, session records | One small repository, one question, three runs |

From X7 and X1 with the repository indexed, one new chat each. Answers: `X7_X1_indexed_answers.md` (not published). No screenshots.

| ID | Observation | Source | Limits |
| --- | --- | --- | --- |
| O-054 | **Reference search was wrong every time it was asked, in this set-up, about a name that exists.** All five calls, each in a different chat, returned 0: `get_current_user` three times and `create_user` twice. Three calls were before indexing and two after | Session records, compared with the source | One computer, one repository, one editor. Cause not known |
| O-055 | **Code0 already has a "not searched" notice, but only on one path.** When the agent asked about `send_sms` without naming a repository, the reply listed the repository under `notSearched`, gave the reason, and advised naming it. When the agent did name it, the reply returned a plain 0 and said the checkout had been searched | Session record | Reply to the agent, not to the user. It means the idea exists in the product; the gap is consistency, and showing it to people |
| O-056 | Frigga's servers do not hold source for repositories indexed from an editor, so a reference search on them relies on the local copy. This matches the privacy promise (O-042) | Text of the notice in O-055 | Explains why a failing local search matters: there is no second source to correct it |
| O-057 | Both answers were correct. X7 said without being asked that this was the only indexed repository and that others were not checked. X1 listed the three correct callers and said the reference lookup "returned no results for this symbol" | Answers, compared with K2 and a Git search | Neither answer said that the zero was wrong, or that the lookup may be broken |
| O-058 | **The wrong zero is not caused by Antigravity.** In VS Code 1.151.1, with the same Code0 version (2.3.5), the same question and the same folder, reference search again returned `"count": 0` for `create_user`. The answer was again correct, and said that "code0's index found no references". Total: six wrong zeros in six calls | Session record, VS Code output log | Same computer and same folder path. Windows and the spaces in the path are still possible causes |
| O-059 | In VS Code, the repository was already connected after sign-in. Signing in to starting the index check took about five seconds | VS Code output log | Same computer, so this was not a test of a new team member |
| O-060 | Code0's own diary learned from this testing. One note says the user asks which repository and commit were searched, so the agent should "state the searched commit and blind spots up front" | Diary file, 19:25 | Written from one user's chats. It supports the PRD idea, but it is the agent's inference, not a user quotation |

From X4, the Graph view, in **Antigravity IDE** with Code0 2.3.5 installed from the VSIX file (not VS Code). The graph was not checked in VS Code. Screenshots: `X4-1.png` to `X4-4.png`. The links were counted separately with [import_links.py](../tools/import_links.py).

| ID | Observation | Source | Limits |
| --- | --- | --- | --- |
| O-061 | The Files view showed "77 nodes · 111 edges · 41 unconnected hidden". It also said that no service-to-service links were found. Arrows, colours and sizes have a legend | `X4-1.png` | The notes about hidden files and missing service links are a strength |
| O-062 | **About two thirds of the real links are missing from the graph.** Leaving out test files, the repository has 318 import links between files. The graph shows 111. Our script gives exactly 111 links and 77 connected files when it ignores two common import styles (O-063, O-064) | `X4-1.png`, script | The totals match exactly, but the links were not compared one by one inside Code0 |
| O-063 | **Frontend links written with the `@/` shortcut appear not to be followed.** The repository defines this shortcut in `frontend/tsconfig.json`. Following it gives 263 frontend links instead of 60 | Script | Inferred from the matching totals. Cause inside Code0 not confirmed |
| O-064 | **The graph says nobody uses `crud.py`, although three application files import it.** Code0's own detail panel for `crud.py` reads "0 in · 2 out · 5 symbols" and "DEPENDED ON BY (0) nothing here imports it". The real importers, `login.py`, `users.py` and `db.py`, are instead shown depending on `backend/app/__init__.py`, which the panel lists as "3 in · 0 out · 0 symbols". In the same way, `app/utils.py`, `deps.py` and `login.py` are shown depending on the empty `backend/app/core/__init__.py` ("3 in · 0 out · 0 symbols") instead of `security.py`. So `from app import crud` is credited to the package file, not the module. These are 6 of the 7 wrong links the script predicted, and each one matches | `X4-5.png` to `X4-10.png`, `X4-3.png`, script | Confirmed in Code0's own panel for these three files. The seventh predicted wrong link (`api/main.py` to `api/routes/__init__.py`) is supported by O-072 |
| O-065 | `models.py` shows "20 symbols · 9 in · 0 out" and `deps.py` shows five incoming arrows. Both match the application code. Test files are left out: seven more test files import `models.py`, and the screen does not mention this | `X4-2.png`, `X4-4.png`, script | Whether tests are left out of the index or only out of the graph is not known |

From the second control check on 21 December: the X1 question asked in VS Code, in a copy of the repository in a folder whose path has no spaces. Sources: the Claude Code session record and the VS Code output log of 21 December.

| ID | Observation | Source | Limits |
| --- | --- | --- | --- |
| O-066 | **The wrong zero is not caused by the space in the folder path.** Reference search again returned `"count": 0` for `create_user`, with the same note and source as before. The agent then searched the files itself and listed the three correct callers, saying that "CodeZero's reference lookup returned nothing, so the list doesn't rely on it". Total: seven wrong zeros in seven calls, across two editors and two folder paths | Session record, compared with the source | Both copies have the same repository name. The tool result does not say which copy on this machine it searched. Windows remains a possible cause |
| O-067 | **Repository discovery stops early without telling the user.** The log said three times: "discovery: search stopped early — read 4000 directories. Narrow code0.repoScanRoots or lower code0.repoScanDepth." This was not seen in the earlier logs, where the folder was shallower | VS Code output log | Seen only in the log. Whether the editor window shows it was not checked. Whether any repository was missed is not known |

From the rest of X4 on 21 December, also in Antigravity IDE: the data layer switched on, in the Modules and Files views. Screenshots: `X4-11.png`, `X4-12.png`.

| ID | Observation | Source | Limits |
| --- | --- | --- | --- |
| O-068 | **The data layer links the tables to one migration file and to none of the code that writes rows.** It shows the `user` and `item` tables. The only file linked to them, with "writes to it" arrows, is the migration `d98dd8ec85a3_edit_replace_id_integers_in_all_models_.py`. It is the only one of the five migrations that contains raw SQL (`UPDATE "user" …`). The other four migrations change the same tables through Alembic calls and are not linked. Four application files add or delete rows in these tables (`crud.py`, `routes/items.py`, `routes/users.py`, `routes/private.py`) and none is linked. The guide says data nodes appear "alongside the code that reads or writes them" (E-035) | `X4-11.png`, `X4-12.png`, compared with the source | **Hypothesis, not confirmed:** raw SQL may be what is detected, since it is the only difference we found between the linked migration and the others. Reads were not checked |
| O-069 | **Aarush's own reaction to the graph:** the Modules view "was relatively easy to understand", and the legend helped. The Files view "was considerably harder to read", with "overlapping labels and crossing connections", so they "had to rely on selecting and inspecting individual files". They suggested "better filtering, highlighting connected nodes and clearer dependency paths" | Aarush's written note, `X4-12.png` | One user, who is also the tester. Selecting a file already highlights its own links and dims the rest (`X4-5.png`), so the gap is in seeing paths across several files, not single links |

From the impact check on 21 December, reported by Aarush.

| ID | Observation | Source | Limits |
| --- | --- | --- | --- |
| O-070 | **No command-palette entry for impact.** Searching "impact" in the Command Palette (Ctrl+Shift+P) with Code0 2.3.5 installed showed no matching command | Aarush's report | **A negative search result only.** It does not show that the documented impact workflow (E-036) is absent: that workflow runs through Chat and the Graph. Other places, such as the file right-click menu, had not been checked yet. No screenshot. The editor for this search was not stated; the graph checks were in Antigravity IDE |
| O-071 | **No impact action on graph nodes or in the file panel, and no right-click on graph nodes.** In Antigravity IDE, left-clicking a file node selects it and opens its details panel. Right-clicking a node does nothing, so a context menu could not be inspected. The details panel shows no impact action | Aarush's report | **A limit of the interface, not proof that impact features are absent.** The documented Chat and Graph workflow (E-036) is a separate capability. The editor's own file Explorer right-click menu was not checked. No screenshot |
| O-072 | **`routes/users.py` is shown with no dependents, although `api/main.py` imports it.** Its panel shows "0 in" and 6 out. The 6 outgoing links match the real count. But `api/main.py` imports it with `from app.api.routes import items, login, private, users, utils`. This is the same pattern as `crud.py` (O-064), and it is the seventh wrong link the script predicted | `X4-13.png`, compared with the source and the script | The panel reads "0 in · 6 out · 10 symbols" and "nothing here imports it". Its six dependencies are `app/__init__.py`, `deps.py`, `config.py`, `security.py`, `models.py` and `app/utils.py`: exactly the script's prediction, with the empty `app/__init__.py` in place of `crud.py`. The panel for `api/routes/__init__.py` was not opened |
| O-073 | **The Tasks panel still offered the old rename plan, with an active "Approve plan" button, the next day.** It sat beside the Graph view, unrelated to the chat or the file being inspected. The panel names the plan and says the agent "has no way to approve it itself" | `X4-13.png` | Second sighting after O-030. Whether keeping unapproved plans open is intended was not established. The published screenshot hides the plan's local path |
| O-074 | **No impact entry in the editor's file right-click menu.** In Antigravity IDE, right-clicking a file in the Explorer showed the usual file actions, such as Run Code, Open With, Select for Compare, Open Timeline, "Claude Code: Add to Chat", Rename and Delete. There was no Impact Analysis, Dependencies or Analyse action, and no item labelled CodeZero or Code0 | `X4-14.png`, Aarush's report | **A negative search only.** Together with O-070 and O-071, no dedicated impact entry point was found **in the places tested**. This does not show that impact analysis is absent: the documented Chat and Graph workflow exists (E-036). Which file was right-clicked was not recorded. VS Code not checked |

From a check on 21 December, reported by Aarush: one collapsed step row opened in an earlier chat. Screenshot: `X1-2.png`.

| ID | Observation | Source | Limits |
| --- | --- | --- | --- |
| O-075 | **Expanding a step row shows the raw tool request and reply.** Under the label "Found uses of `create_user`", the expanded row showed the request (`"symbol": "create_user"`, `"repo": "fastapi/full-stack-fastapi-template"`) and the reply: `"count": 0`, `"references": []`, `"truncated": false`, the note "Name-based (lexical) references from the working tree — may include unrelated same-named symbols." and the source "this machine's checkout (includes uncommitted changes)". So the count and source **are** available to the person, one click away. The collapsed label still says "Found uses of" for a count of 0, and the reply has no coverage status and no sign that this zero may be wrong | `X1-2.png`, Aarush's report | One row, in one earlier chat; which run it came from was not recorded. Rows for other tools, such as the repository list, were not opened. The reply shows the source but not the commit or index status |

## Gaps

| Gap | How to close it |
| --- | --- |
| Hands-on evidence covers set-up, search, routes, planning and the graph. Feature mapping, Git Tree, skills and task execution were not tested | State this in the report |
| No interviews with Code0 users | State this openly in the report. Propose five short interviews as the first validation step in the PRD |
| Industry statistics quoted by Frigga (Stack Overflow, DORA, METR, GitClear, Atlassian) | Read the original sources before citing any number |
| Cross-repository behaviour | Add a second repository if time allows. Otherwise state it was not tested |
