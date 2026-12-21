# Capability Audit and Feature Coverage

Covers Code0 2.3.5. Built from the published manifest, the Marketplace README, the guides, the FAQ and the product page.

**Testing has only just begun:** installation, sign-in and one greeting. "Documented" means Frigga describes it, not that it works. After each session, fill in *Explored*, *Tested* and *Observation*.

## How Code0 fits together

Code0 is the map and the approval desk. The coding agent (Claude Code, for example) is the builder.

| Layer | What it does | Who provides it |
| --- | --- | --- |
| Context | Reads the repositories you add and records how the parts connect | Code0 |
| Plan | Turns a request into a plan a person must approve | Code0, written by the agent |
| Execution | Reads code in depth, edits files, runs commands | The agent, with your own subscription |

This split matters for every idea in the assessment. Frigga cannot make Claude or Codex smarter. It can make them **better informed, better controlled and easier to check.** Strong opportunities sit there.

## Coverage matrix

| Test label | Meaning |
| --- | --- |
| Must | Needed for the report, the reflection or the PRD |
| Quick look | Open it, take a screenshot, note one observation |
| Optional | Only if time allows |
| Throwaway copy | Changes files or history, so never on the exploration clone |
| Do not run / Look only | Would share data, remove data or publish |
| Not testable | Needs a team, several repositories or a private server |


### Set-up and account

| ID | Feature | Documented in | Test label | Explored | Tested | What to look for | Observation | Possible improvement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F01 | Install and first launch | Install guide | Must | Yes | Yes | Time it; first run cannot be repeated | Works in Antigravity from a VSIX file (O-001) | |
| F02 | Sign in, email code, choose organisation, seat check | Install guide | Must | Yes | Partly | Same | Signed in nine seconds after start; no seat message in chat (O-002, O-003) | |
| F03 | Add a repository (+) | README | Must | Yes | Yes | Add only the exploration repository | Clear notice about what is shared (O-042). Hard to find at first (O-039) | Offer it in the chat's empty state (L9) |
| F04 | Local indexing, status labels, Show Indexing Status | README | Must | Yes | Partly | Compare status before and after a refresh | About three seconds for 220 files (O-043). The "not indexed" status was cut off (O-040) | Say what was left out, and show the status in Chat |
| F05 | Re-index a repository | Manifest | Quick look | No | No | – | | |
| F06 | Share This Window's Repositories with Your Team | README | Do not run | No | No | Sends every open repository's code map | | |
| F07 | Remove a repository; graph capacity limit | README | Do not run | No | No | Until all tests are finished | | |
| F08 | Repository discovery settings (roots, depth, exclusions) | Manifest | Must | No | No | Is the E: drive clone found? | | |
| F09 | Automatic updates, Check for Updates | README | Quick look | No | No | – | | |

### Understand

| ID | Feature | Documented in | Test label | Explored | Tested | What to look for | Observation | Possible improvement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F10 | Files view | Multi-repository guide | Must | Yes | Partly | – | The only place seen so far that states "not indexed" to the user (O-040) | |
| F11 | Graph: Modules and Files views, grouping | Code Graph guide | Must | Yes | Partly | – | 111 of 318 real links shown; `crud.py` shown with no dependents (O-062 to O-064) | Show how many imports could not be followed |
| F12 | Graph filters: repository, third-party packages, data layer | Code Graph guide | Must | Yes | Partly | Are the `user` and `item` tables found? | Both tables found. Only one migration is linked to them; the four application files that write rows are not (O-068) | Link the code that writes rows through the ORM, such as `session.add` |
| F13 | Graph detail panel: Depended on by, Depends on | Code Graph guide | Must | Yes | Yes | Checked against known import counts | Correct for `deps.py` and `models.py`; says "nothing here imports it" for `crud.py`, which has 3 importers (O-064, O-065) | Say when an import could not be matched to a file, instead of "nothing here imports it" |
| F14 | Guessed links, confidence, Verify | Code Graph guide | Quick look | Yes | No | May need a second repository | A "Verify inferred edges" button is on the graph toolbar (`X4-11.png`). Not used: there is only one repository | |
| F15 | Show Repository in Graph | README | Quick look | No | No | – | | |
| F16 | Functions: list of areas, Name all features | Feature Mapping guide | Must | No | No | Uses the agent; names are shared | | |
| F17 | Feature map: Entry, Goes Through, Reads / Writes; sub-parts | Feature Mapping guide | Must | No | No | – | | |
| F18 | Trace one function or request end to end | README | Must | No | No | Is this separate from F17? | | |
| F19 | Text, symbol and reference search across repositories | FAQ | Must | Yes | Partly | Repeat with an index | With nothing indexed, reference search returned a wrong zero without a warning, in three separate chats. Text search did the same (O-022, O-023, O-028, O-033). **Reference search was still wrong after indexing**: six wrong zeros in six calls, in two editors (O-047, O-054, O-058). One path already reports what was not searched (O-055) | Never return a bare zero; say what was searched (L2) |
| F20 | Repository overview, routes, settings, owners | FAQ | Must | Yes | Partly | Through Chat | The repository list warns when nothing is indexed (O-023). **The route list missed 5 of 23 routes, all administrator-only, without saying so** (O-048, O-049), and named the wrong framework (O-050) | Report routes that could not be read |
| F21 | Impact Analysis | Product page; impact workflow in the "Build a feature" guide (E-036) | Must | Partly | Partly | Find out where it is, if it exists as a feature | Documented as a workflow across Chat, Graph and Vörr, not as a screen (E-036). No impact entry in the Command Palette (O-070) or the graph's file panel, and graph nodes have no right-click menu (O-071). Nor in the Explorer's file right-click menu (O-074). So no dedicated entry point was found in the places tested, all in Antigravity. These are negative searches, not proof of absence; the documented workflow exists (E-036). Its single-repository parts were tested in X1, X3 and X4, with the gaps in O-064, O-066 and O-068. Cross-repository inferred edges were not tested | See OPP-13 |

### Chat and agents

| ID | Feature | Documented in | Test label | Explored | Tested | What to look for | Observation | Possible improvement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F22 | Chat answers with file references and run cost | Chat guide | Must | Yes | Partly | Does the token figure include cached input? | A greeting showed 144 tokens, leaving out 79,486 cached input tokens (O-005). File references were correct in X3 and X1 (O-021, O-032). Step labels say "Found uses of" even for 0 results (O-036) | Show the full token count (L8) |
| F23 | Detecting installed agents, Locate a CLI | README | Must | Yes | Partly | Claude Code 2.1.318 is installed | Claude connected and replied. Whether it was found without help is not recorded | |
| F24 | OpenRouter: connect, status, disconnect, paid models | README | Optional | No | No | Needs another account; keep paid models off | | |
| F25 | Switch provider during a conversation | README | Optional | No | No | Needs two providers | | |
| F26 | Lead agent and five specialists | README | Quick look | No | No | Try Bug Hunter or Security Reviewer, read-only | | |
| F27 | Custom agents | README | Quick look | No | No | Open the screen; creating one is optional | | |
| F28 | Agent memory: diary and fact sheet | README | Quick look | Yes | Partly | – | The agent saved notes twice (O-020, O-027). The second will be out of date once the repository is indexed | Let notes expire when the index changes |
| F29 | Skills, including those inside a repository | README | Must | No | No | Security-relevant | | |
| F30 | Token budget for helper agents | Manifest | Quick look | No | No | – | | |

### Plan and execute

| ID | Feature | Documented in | Test label | Explored | Tested | What to look for | Observation | Possible improvement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F31 | Auto mode, `/plan`, `/quick` | Execution modes guide | Must | Yes | Partly | Use `/plan` | `/plan` works, and asked one useful question first (O-010) | |
| F32 | Planned mode | Execution modes guide | Must | Yes | Partly | Confirm that nothing is edited before approval | No files changed while planning (O-012). A blocked edit has not been seen | |
| F33 | Normal mode | Execution modes guide | Optional | No | No | Edits files: use a throwaway copy | | |
| F34 | Coffee Mode | Coffee Mode guide | Optional | No | No | Edits files: use a throwaway copy | | |
| F35 | Clarification questions | Chat guide | Must | Yes | Yes | Part of the plan test | One relevant question, with a recommendation (O-010) | |
| F36 | Plan review: warnings, phases, allowed commands | Chat guide | Must | Yes | Partly | **Read the warnings closely** | Clear summary and command list. No warnings, and nothing about the missing index (O-018, O-019) | Show what the plan was based on (L10) |
| F37 | Tasks: run one, run all, evidence of completion | FAQ | Optional | No | No | Needs an approved plan | | |
| F38 | Your work and Team's work | README | Look only | No | No | Needs a second member to test fully | | |
| F39 | Automatic commit for each task | README | Optional | No | No | Throwaway copy only; see D1 | | |
| F40 | Checking every repository before a push | README | Not testable | No | No | Needs several repositories we can push to | | |

### Git

| ID | Feature | Documented in | Test label | Explored | Tested | What to look for | Observation | Possible improvement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F41 | Commit graph and uncommitted-changes row | Git Tree guide | Must | No | No | – | | |
| F42 | Stage, commit, fetch, pull, push | README | Do not run | No | No | Adds a co-author trailer (E-023); never push here | | |
| F43 | Branches, tags, drag to merge | Git Tree guide | Throwaway copy | No | No | – | | |
| F44 | Merge, rebase, reset, conflict resolution | Git Tree guide | Throwaway copy | No | No | – | | |
| F45 | Stashes | Git Tree guide | Throwaway copy | No | No | – | | |
| F46 | Compare branches | Git Tree guide | Quick look | No | No | – | | |
| F47 | Blame, inline blame, file history | Git Tree guide | Must | No | No | – | | |
| F48 | AI help summarising commits | Product page only | Quick look | No | No | Find out where it is | | |

### Everything else

| ID | Feature | Documented in | Test label | Explored | Tested | What to look for | Observation | Possible improvement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F49 | Session Usage (1 to 90 days) | README | Quick look | No | No | After the chat tests | | |
| F50 | Settings view: profile, tabs, mascot | README | Quick look | No | No | – | | |
| F51 | CodeZero output log | README | Must | No | No | Save it after the first run | | |
| F52 | Self-hosted address settings | Manifest | Not testable | No | No | Needs a private deployment | | |

**Total: 52 features. Explored at least partly: 19. Tested at least partly: 18. Fully tested: 4.** Labels: Must: 25; Quick look: 12; Optional: 6; Do not run: 3; Throwaway copy: 3; Not testable: 2; Look only: 1.

## Leads to test

L1 to L7 come from reading the documentation, and L8 to L10 from the first sessions. They are **guesses until tested**, and any of them may turn out to be solved already.

| Lead | What the documents suggest | What would disprove it | Experiment |
| --- | --- | --- | --- |
| L1. A plan can miss affected code without saying so | Frigga tells users to compare the plan with the affected code themselves (E-019), and edits then go ahead inside approved repositories (E-021) | The plan's warnings already list affected files it leaves out. **Run A: not supported.** The plan was complete and stated its exclusions (O-013, O-014) | X6 run B |
| L2. "Nothing found" may not say what was searched | Code0 records coverage (E-015), but users are told to ask for it (E-016). Vörr already shows it (E-017) | Answers already state the repositories, commit and gaps. **X3 without an index: partly supported.** Code0's search returned a wrong zero with no warning, twice (O-022, O-028). The agent noticed both times, but gave full coverage only when asked (O-024, O-029). **X7 and X1 without an index: supported as an inconsistency.** X7 was fully open (O-034), X1 was misleading about the index (O-035), and text search also returned a wrong zero (O-033) **X3 with an index: strongly supported.** The wrong zero remained (O-047), and an incomplete route list was presented as a plain count (O-048). **Correction to the idea:** Code0 already has a `notSearched` notice for the agent on one path (O-055), so any proposal must extend it, not invent it. The wrong zero also appears in VS Code (O-058) | Copy in a path without spaces |
| L3. Matching by name mixes up different functions | Stated openly by Frigga (E-013) | Results separate same-named functions correctly. **X1: not supported for the answer**, with or without an index (O-032, O-057) | X2 |
| L4. Indirect links are missed | Dependency injection is listed as a blind spot on the testing page | All 17 protected routes are found. **X3 without an index: not supported for the answer**, because the agent found all 17 by reading files (O-021). **With an index:** Code0's own tools missed the link and 5 routes; the agent made up for it (O-047 to O-051). **X4: strongly supported for the graph**, which shows about a third of the real links (O-062) | – |
| L5. A cloned repository can quietly instruct the agent | Skills load from the repository (E-024) | Code0 asks before trusting them | X8 |
| L6. First-run set-up has avoidable waiting and dead ends | Separate seat (E-007), manual refresh (E-028), Codespaces issue (E-027) | Set-up is quick and explains itself | X0 |
| L7. Documents contradict each other on trust topics | D1 to D7 in the evidence register | Already confirmed as a documentation finding | – |
| L8. The token figure hides most of what a turn uses | Seen in every session checked (O-005, O-011, O-031, O-038) | A tooltip or another screen already shows the full figure, or later turns include it | X1, X3, X6 |
| L9. The empty state does not guide a new user | Seen once: the chat invites questions about "this repo" when none is connected (O-004) | The Files view or another screen explains the next step | X0 |
| L10. Code0 plans without an index and does not say so clearly | Seen once (O-008): the only notice is inside a collapsed technical row. Closely tied to L2 | The approval screen shows a clear warning. **Checked: it does not** (O-018) | Repeat with an indexed repository |

**After X6 run A, L2 and L10 look strongest, and L1 has weakened.** The plan did not miss anything. What was missing was a clear statement of what the plan was based on: Code0 knew that nothing was indexed and did not tell the user plainly. The approval screen did not say so either (O-018). Next, compare the same questions with and without an index.
