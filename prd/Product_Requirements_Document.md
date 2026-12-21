# Product Requirements Document: Coverage Receipt

## 1. Document control

| | |
| --- | --- |
| **Product** | Code0 (CodeZero), the VS Code extension by Frigga Cloud Labs. Version studied: 2.3.5 |
| **Feature** | Coverage Receipt: declared scope, gap status and a zero-result guard for Code0's search tools, with a coverage line under each answer |
| **Version** | 1.1, draft for review. 1.1 tightens the status rules, symbol search, the expected repository set, the status order, privacy, the record limit and the acceptance tests |
| **Date** | 21 December 2026 |
| **Author** | Ch Aarush Udbhav, candidate for the Product Management Internship |
| **AI assistance** | Claude Code assisted with repository analysis, supporting verification scripts, research organisation, and document drafting. ChatGPT assisted with critical review of product findings and documents, and drafting of learning-reflection text.<br><br>I personally conducted the Code0 product exploration, reviewed the findings and supporting evidence, made the product decisions, and take responsibility for the final submission. |
| **Status** | Proposed. Not reviewed by Frigga. Built from one person's testing, not from Frigga's internal data |
| **Intended audience** | Code0 product, design and engineering teams; the internship hiring panel |
| **Related documents** | [Feature Proposal 1](../feature-proposals/Coverage_Receipt.md), [Opportunities](../product-strategy/Product_Opportunities.md), [Evidence Register](../evidence/Evidence_Register.md) |

**How to read the evidence.** IDs such as O-066 or E-016 point to rows in the Evidence Register:

- **O-** rows were observed in our own Code0 sessions.
- **E-** rows are what Frigga's documents say.
- **D-** rows are places where those documents disagree.

Each row states its limits. **Baselines** come from our experiments only. **Targets** are proposals, and each one says whether it still needs a baseline.

## 2. Executive summary

When a developer asks Code0 "who uses this?", Code0's tools search the code and the coding agent writes the answer. In our experiments, Code0's reference search returned 0 for functions that are used, in all 7 calls we made (O-066). Nothing in the result showed that it might be wrong. The final answers were still correct, because the agent distrusted the zeros and read the files itself (O-051, O-066). That safeguard belongs to the agent, not to Code0.

Code0 already knows much of what is needed to do better. It records the repository, commit, index status and last error (O-052). On one path, it already tells the agent what it did not search (O-055). The person can open each search's raw reply by expanding a collapsed step in the chat, which shows the count and source (O-075). But that is hidden by default, it is raw data with no coverage status, and the label above it can say "Found uses of" for a count of 0 (O-036). Beyond that, the person learns what was searched only if the agent passes it on, and in our sessions that varied from chat to chat (O-034, O-035).

So this feature does not add information that is entirely missing. **It makes information Code0 already has consistent, accurate and visible by default**, and adds a check on zeros.

**Coverage Receipt** makes three changes:

1. Every search result states its **declared scope** and one of four **statuses**: `no_known_gaps`, `possibly_incomplete`, `not_searched` or `failed`. A result is `no_known_gaps` only when no known limitation applies. A result that was cut short, or that came from a partial or out-of-date index, is never clean, however many results it has.
2. A **zero-result guard** checks a 0 from reference, text or symbol search against a plain-text scan of the same files before returning it.
3. Code0, not the agent, shows a one-line **receipt** under each answer, with details on request.

**Value:**

- Developers can judge an answer without knowing which follow-up questions to ask.
- A wrong "nothing uses this" becomes visible before someone deletes or changes code that is in use.
- The protection works with every agent Code0 supports.

**Effort:** about four to six weeks to a first internal release, for a small team. This is an estimate, explained in section 14.

## 3. Background and context

### The product

Code0 is a VS Code extension that helps developers and AI coding agents understand software before changing it. It indexes the repositories a team adds, answers questions through a chat, and puts larger changes through a plan that a person approves (E-018). The work is split in two (E-009):

- **Code0 owns the context:** the code map, relationships and plans.
- **The coding agent owns execution:** for example Claude Code, Codex or Copilot (E-008).

Frigga cannot make the agent reason better. It **can** make what Code0 hands to the agent, and shows to the person, correct and honest about its gaps.

### Current capabilities relevant to this feature

| Capability | Status | Evidence |
| --- | --- | --- |
| Reference search, text search and route list, available to the agent as tools | Observed | O-022, O-033, O-048 |
| Each search reply carries a count, a `truncated` flag, a note and a source | Observed in tool replies | O-022 |
| A `notSearched` list with a reason, on one path: when no repository is named | Observed | O-055 |
| The index record holds status, commit, time, file and symbol counts, and last error | Observed | O-052 |
| The Files view shows "not indexed" for a repository | Observed; the text was cut off at the default width | O-040 |
| Chat shows a collapsed label for each tool step. Expanding it shows the raw tool request and reply: count, references, `truncated`, note and source | Observed. The label can contradict the reply | O-036, O-075 |
| Code0 tracks which repository and commit were searched, and whether a result was cut short | Documented. The `truncated` flag and the source can be seen in an expanded step; the commit was not seen there | E-015, O-075 |
| Frigga's other product, Vörr, shows coverage to users | Documented | E-017 |

### What we found

We tested Code0 2.3.5 against `fastapi/full-stack-fastapi-template` (commit `1924503`), using answers worked out from the source code beforehand.

| Finding | Evidence |
| --- | --- |
| Reference search returned 0 for used functions in all 7 calls we made. This happened before and after indexing, in Antigravity and VS Code, and in two folders on one Windows computer | O-022, O-028, O-033, O-047, O-054, O-058, O-066 |
| Plain text search also returned 0 once, for a name on 30 lines | O-033 |
| The route list returned 18 of 23 routes. The 5 it missed are all administrator-only, and it gave no warning | O-048, O-049 |
| The step label read "Found uses of `create_user`" for a search that found none | O-036 |
| Answers differed in openness. One said plainly that nothing was indexed. One implied the opposite. Others said what was searched only when asked | O-034, O-035, O-024, O-025 |
| Final answers were correct every time. The agent read the files itself | O-021, O-032, O-051, O-057, O-066 |
| Frigga's guide tells users to ask what was searched before trusting "nothing calls this" | E-016 |

### Why this opportunity was chosen

| Criterion | Assessment |
| --- | --- |
| User value | It protects the decision Code0 exists for: whether a change is safe. A wrong "unused" is the costliest kind of wrong answer |
| Evidence | The strongest of all 13 opportunities. It was repeated 7 times and checked against the source code |
| Feasibility | High. It builds on fields and records Code0 already has (O-052, O-055). The checks run on the local checkout the search already uses (O-056). Its privacy boundaries are proposed requirements, to be verified before release (section 9) |
| Strategic fit | It strengthens Code0's own role as the context layer (E-009). It also feeds the documented impact workflow (E-036) and plan approval (Proposal 3) |
| Differentiation | Agents' own search tools return results without saying what they cover. A receipt produced by the context layer, consistent across agents, is something Code0 can offer that a single agent cannot. Vörr already sets this pattern inside Frigga (E-017) |

## 4. Problem statement

| | |
| --- | --- |
| **User** | A developer, or the lead reviewing their work, who relies on Code0's answer to decide whether a change is safe |
| **Problem** | They cannot tell from the answer what was searched, or whether a "nothing found" result may be wrong |
| **Situation** | Before renaming, deleting or changing a function, route or table, they ask Code0 who uses it |
| **Current limitation** | Code0's search tools can return a bare 0 even when the name appears in the files (O-066). Code0 records coverage, but shows people only the raw reply inside a collapsed step, under a label that can contradict it (O-075). Whether the answer mentions gaps depends on the agent (O-034, O-035) |
| **Impact** | If the agent trusts a wrong zero, the answer says something is unused when it is not. Code that is in use is then changed or deleted. In our sessions the agent caught every wrong zero, but nothing in Code0 makes sure of that |
| **Evidence** | O-022 to O-066 (wrong zeros), O-048 (short route list), O-034 and O-035 (inconsistent openness), O-052 and O-055 (data already held), E-016 (users told to ask) |

## 5. Objectives and non-objectives

### Objectives

| ID | Objective | Measured by |
| --- | --- | --- |
| OBJ-1 | No search result with a detectable gap reaches the person without a visible gap status | Silent-gap rate (M-1) |
| OBJ-2 | A person can say what an answer was based on, from the screen alone | Usability task success (M-6) |
| OBJ-3 | The protection works the same way whichever agent is used | Receipt shown for every answer that used Code0's tools (M-3), across supported agents |
| OBJ-4 | The guard does not make searches noticeably slower or raise false alarms too often | Added time (M-9) and false-alarm rate (M-2) |

### Non-objectives

- **Fixing the root cause of the wrong zero.** That is a separate bug fix. This feature makes the problem visible, and it stays useful after the fix, because other gaps will remain.
- **Proving completeness.** No static search can promise it has found everything. The feature reports known gaps within a declared scope.
- **Showing coverage in the Graph or on the approval screen.** These are covered by Proposals 2 and 3, which reuse this feature's data.
- **Changing what the agent writes.** The receipt sits beside the agent's answer and does not edit it.
- **Sending new data off the machine.** This is a proposed requirement (section 9, Privacy), not a description of today's product. Where Code0 stores chats, and what its telemetry sends, have not been verified.

## 6. Target personas

These personas are based on Frigga's stated audience (E-037) and on our sessions. **No Code0 users were interviewed.** The "assumed" column should be validated with five short interviews (section 14).

| Persona | Researched (source) | Assumed |
| --- | --- | --- |
| **P1. Developer changing shared code** ("Dev") | Code0 is for developers whose systems span many repositories (E-037). Guides tell them to check callers and incoming imports before a change (E-016, E-034) | Asks "who uses this?" several times a week. Reads answers quickly. Will not ask follow-up questions unless something looks wrong |
| **P2. New team member** ("Newcomer") | Frigga has an onboarding guide (E-033). Our tester, new to this codebase, could not find where to add a repository after 30 minutes (O-039) | Cannot judge whether an answer is complete, and does not know what to ask |
| **P3. Lead who reviews changes** ("Lead") | Code0 is for "the engineering leads who review their changes" (E-037). Only a person approves a plan (E-018) | Reviews answers and plans they did not watch being made. Needs to know what they rest on, in seconds |

## 7. User stories

| ID | Story | Acceptance criteria |
| --- | --- | --- |
| US-01 | As **Dev**, I want a "nothing found" result to tell me if it might be wrong, so that I do not delete code that is in use | When reference search finds no references but the name appears in the searched files, the receipt is amber and says "possibly incomplete", giving the number of text matches (FR-003, FR-009) |
| US-02 | As **Dev**, I want to see what was searched without asking, so that I can judge the answer in seconds | Every answer that used Code0's tools shows a receipt naming each repository and the commit or working-tree state searched (FR-001, FR-009) |
| US-03 | As **Newcomer**, I want the screen to tell me when part of the code was not searched, so that I do not need to know which questions to ask | Repositories that were requested but not searched appear in the receipt as "not searched", with a reason (FR-006, FR-009) |
| US-04 | As **Lead**, I want to open the details of an answer's searches, so that I can check what a teammate's answer rested on | "Details" lists every tool call with its scope, status and reason, and stays available when the chat is reopened (FR-010, FR-014) |
| US-05 | As **Dev**, I want the step labels to match what happened, so that a failed search does not look successful | A search with 0 results never shows "Found uses of". It shows a label that matches its status (FR-011) |
| US-06 | As **Lead**, I want to copy a receipt into a review or pull request, so that others can see the basis of a decision | "Copy" puts a plain-text receipt on the clipboard (FR-015) |
| US-07 | As any user, I want the answer to arrive even if the receipt cannot be built, so that the feature never blocks my work | If building the receipt fails, the answer still shows, with "Receipt unavailable" and a retry link (FR-013) |

## 8. Functional requirements

Priorities use MoSCoW: **Must** for the MVP, **Should** if time allows in the MVP, **Could** for later.

### FR-001. Declared scope on every search result

| | |
| --- | --- |
| **Description** | Every reply from reference search, text search, symbol search and the repository overview states the scope it covered. The scope includes: <br>• repositories <br>• branch and commit, or "working tree, including uncommitted changes" <br>• the file set: indexed files or the full checkout <br>• the index state, if the search used the index: complete, partial or out of date, from the index record (O-052) <br>• declared exclusions, such as ignored files or skipped file types <br>• coverage limitations: anything the tool knows it missed inside the scope, such as files skipped after a parse error, results cut short, or repository discovery that stopped early (O-067) <br>Declared exclusions are part of the scope and do not change the status by themselves. Coverage limitations do (FR-002) |
| **User-facing behaviour** | Shown in the receipt and in Details. Included in the reply the agent reads |
| **Priority** | Must |
| **Acceptance criteria** | For each of the four tools, the reply contains every scope field. Where a field is unknown, the reply says "unknown" rather than leaving it out |
| **Dependencies** | Index record (O-052); existing `source` field (O-022) |

### FR-002. Gap status and reason

| | |
| --- | --- |
| **Description** | Every reply carries a `status`: `no_known_gaps`, `possibly_incomplete`, `not_searched` or `failed`. Every status except `no_known_gaps` has a reason in plain words |
| **User-facing behaviour** | The status sets the receipt's colour and words (FR-009) |
| **Priority** | Must |
| **Acceptance criteria** | A reply never has a missing or unknown status. `no_known_gaps` is never shown as "complete", "all" or "every" in any text. A reply with results and `truncated: true` is never `no_known_gaps` (AC-16) |
| **Dependencies** | FR-001 |

**Status rules.** A status is set for each repository in a call's scope. The rules are checked in this order, and the first one that matches sets the status:

| Order | Condition | Status | Reason shown |
| --- | --- | --- | --- |
| 1 | The tool errored for this repository | `failed` | The error message |
| 2 | The repository is in the expected set (FR-006) but could not be searched: not indexed, not on this machine, or indexing failed | `not_searched` | Why it was not searched |
| 3 | The reply was cut short: `truncated` is true | `possibly_incomplete` | "Results cut short: showing N" |
| 4 | The search used the index, and the index is partial (not finished, or a last error is recorded) or out of date (indexed commit differs from the checked-out commit, or uncommitted changes exist that the index does not include) | `possibly_incomplete` | The index state, for example "index at 1924503, checkout at a newer commit" |
| 5 | Another coverage limitation is known for this scope: files skipped after a parse or size error, or repository discovery that stopped early on an organisation-wide search (O-067) | `possibly_incomplete` | The limitation |
| 6 | The result count is 0, and the zero-result guard (FR-003, FR-004) found text matches or did not finish | `possibly_incomplete` | "Name appears on N lines as text; no references found", or "gap check did not finish" |
| 7 | None of the above | `no_known_gaps` | None |

- **A positive result is not automatically clean.** Rules 3 to 5 apply to every result, whatever its count.
- **The call's status** is the most serious status among its repositories (order in FR-009). It sets the step label (FR-011).
- **Observed and proposed.** The `truncated` field exists in today's replies (O-022), and Frigga documents that Code0 tracks whether a result was cut short (E-015). What sets the field is not documented; phase 2 confirms it (Q-5). The index record already holds status, commit and last error (O-052). The discovery limit was seen only in a log (O-067). Using these fields to set a status is proposed.

### FR-003. Zero-result guard for reference search

| | |
| --- | --- |
| **Description** | When reference search would return 0, it first scans the same scope for the name as plain text (whole word, case-sensitive). If any matches exist, the status becomes `possibly_incomplete`, the reason is "name appears on N lines as text; no references found", and N is included. <br>**Qualified names:** for a dotted name such as `crud.create_user` or `app.crud.create_user`, the guard searches for the last part, `create_user`. The reason names both the query and the word searched. Matches of that word elsewhere, such as other functions with the same name, are expected; this is one reason they stay unverified (FR-005) |
| **User-facing behaviour** | An amber receipt; the step label changes (FR-011) |
| **Priority** | Must |
| **Acceptance criteria** | **Reproduction test:** with `fastapi/full-stack-fastapi-template` at `1924503`, a reference search for `create_user` that returns no references must come back `possibly_incomplete`, with N greater than 0. A name that appears nowhere returns `no_known_gaps` with a count of 0, provided FR-002 rules 1 to 5 do not apply. Qualified names: AC-19 |
| **Dependencies** | Local checkout access (O-056) |

### FR-004. Zero-result guard for text search and symbol search

| | |
| --- | --- |
| **Description** | **Text search:** when text search would return 0, a direct scan of the same files re-checks the result. If the scan finds matches, the result is `possibly_incomplete`. <br>**Symbol search:** when symbol search finds no definition, the same scanner checks the scope for the name as text (last part of a dotted name, whole word). <br>• Matches found: `possibly_incomplete`, with the reason "no symbol found; name appears on N lines as text". <br>• No matches: `no_known_gaps` with a count of 0. The reason states that a text scan also found nothing, so the zero has been checked by a second method. <br>• Scan did not run or finish: `possibly_incomplete`, "gap check did not finish". A zero is never presented as checked when it was not |
| **User-facing behaviour** | As FR-003 |
| **Priority** | Must |
| **Acceptance criteria** | A seeded test where the main text search is forced to return 0 for a present word results in `possibly_incomplete`. Symbol search: AC-18 |
| **Dependencies** | FR-003's scanner |
| **Evidence note** | Symbol search was not tested in our sessions. This requirement closes the same gap as FR-003 for a tool with the same kind of zero; it does not respond to an observed symbol-search failure |

### FR-005. Text matches are supporting evidence only

| | |
| --- | --- |
| **Description** | Text matches found by the guard are never added to the list of references or callers. They may be listed separately as "unverified text matches", with file and line |
| **User-facing behaviour** | In Details, under a separate heading: "Unverified text matches (may include comments and other functions with the same name)" |
| **Priority** | Must |
| **Acceptance criteria** | No reply puts guard matches in its `references` array. The heading text appears whenever matches are listed |
| **Dependencies** | FR-003, FR-004 |

### FR-006. "Not searched" on every path

| | |
| --- | --- |
| **Description** | Extend the existing `notSearched` field (O-055) to every path. <br>**Expected repository set**, decided when the search runs: <br>• **Repositories named in the request:** each one named. <br>• **Organisation-wide search, no repository named:** every repository in the list Code0 already returns for the team and this workspace (the repository list, O-023). <br>Any repository in the expected set that was not searched is listed as `not_searched` with a reason, whether or not a repository was named. <br>**Only known repositories.** Code0 reports only repositories it knows about. It never implies that the organisation has no others. Organisation-wide scope reads "N of M repositories known to Code0". If repository discovery stopped early (O-067), the reply says so, and FR-002 rule 5 applies |
| **User-facing behaviour** | "1 repository not searched" in the receipt, with names and reasons in Details |
| **Priority** | Must |
| **Acceptance criteria** | **Reproduction test:** the `send_sms` question from X7 (O-037) gives the same `not_searched` list whether or not the agent names the repository. Organisation-wide set: AC-23 |
| **Dependencies** | Existing `notSearched` logic |

### FR-007. Status included in the agent's reply text

| | |
| --- | --- |
| **Description** | The tool reply that the agent reads states the status and reason in its first line, before the results |
| **User-facing behaviour** | None directly. Agents are more likely to act on the gap |
| **Priority** | Must |
| **Acceptance criteria** | The first line of every reply with a non-clean status starts with the status word |
| **Dependencies** | FR-002 |

### FR-008. Per-answer receipt record

| | |
| --- | --- |
| **Description** | During each turn, Code0 records every one of its tool calls: tool name, query, scope, status, reason and counts. The record is stored with the chat message |
| **User-facing behaviour** | None directly; it feeds FR-009 and FR-010 |
| **Priority** | Must |
| **Acceptance criteria** | The record holds one entry per Code0 tool call in the turn, in order. Record limit: AC-22 |
| **Dependencies** | FR-001, FR-002 |

**Record limit.** Nothing is dropped silently. Counts are never capped; only lists are shortened, and always with a visible notice. The limits below are proposed values, to confirm in phase 2:

- **Calls 1 to 200:** a full entry each: tool, query, scope, status, reason and counts.
- **Call 201 onward:** a short entry each: tool, status, reason, repositories and counts. The query text and text-match locations are not kept.
- **The receipt line** is computed from every call, full or short.
- **Details** shows the short entries under the notice "Calls 201 to N are shown in short form: query text and match locations were not kept". Copy (FR-015) includes the same notice.
- **Unverified text matches** follow the same rule: up to 100 locations per entry, with the total count and the notice "Showing 100 of N matches".

### FR-009. Receipt line under each answer

| | |
| --- | --- |
| **Description** | One line under every answer that used Code0's tools, built with these rules: <br>(1) The colour and order follow the most serious status: `failed` (red), then `possibly_incomplete` (amber), then `not_searched` (amber), then `no_known_gaps` (grey). <br>(2) Every non-clean status is named with its own count, in that order. Counts are never merged or hidden behind the most serious status. `failed` and `possibly_incomplete` are counted in searches; `not_searched` in distinct repositories, because that is what the person acts on. Details keeps the status of every call and repository. <br>(3) The scope is the union of all calls' scopes, with each repository shown once per distinct commit or working-tree state. <br>(4) A later call does not erase an earlier gap. <br>(5) The line is grey only if every call is `no_known_gaps` |
| **User-facing behaviour** | Grey: "Searched full-stack-fastapi-template @ 1924503 (working tree) · no known gaps". Amber: "… · 1 search possibly incomplete · 1 repository not searched" |
| **Priority** | Must |
| **Acceptance criteria** | Test table AC-05 to AC-09 (section 16) |
| **Dependencies** | FR-008 |

**Why this order.** The order decides only the colour and which count is listed first. Every count is always shown.

1. **`failed` first.** The search gave nothing usable for its scope, and for a reason nobody expected. No part of it can be relied on, and the person must act (retry) before anything else.
2. **`possibly_incomplete` second.** The search ran and returned something, but there is a known reason it may be wrong inside the scope it searched, and the size of the gap is unknown. It is the status most likely to mislead, because it looks like an answer.
3. **`not_searched` third.** The gap is known and bounded. The person can see exactly which repository is missing and why, and can index it.
4. **`no_known_gaps` last.**

*Alternative considered:* putting `possibly_incomplete` first, because it is the most likely to mislead. Not chosen: no count is hidden either way, and a failed search needs action first. Phase 1 usability sessions should check that people read red and amber this way (M-6).

### FR-010. Details view

| | |
| --- | --- |
| **Description** | "Details" on the receipt opens a list of each tool call: tool, query, scope, status, reason and result count. It includes FR-005's unverified matches, if any |
| **User-facing behaviour** | Opens under the line. Closes with the same control or Esc. Shows the first 20 calls, then "Show all N" |
| **Priority** | Must |
| **Acceptance criteria** | Every entry in the receipt record appears in Details, full or short (FR-008 record limit). It can be opened and closed with the keyboard |
| **Dependencies** | FR-008 |

### FR-011. Status-aware step labels

| | |
| --- | --- |
| **Description** | The collapsed step labels in the chat follow the result. Examples: "Found 3 references to `create_user`"; "Found 50 references to `create_user` (cut short)"; "No references found to `create_user` (possibly incomplete)"; "Not searched: billing-api (not indexed)" |
| **User-facing behaviour** | Labels never say "Found uses of" for 0 results (O-036). Expanding a step still shows the raw reply, as today (O-075), now with the status first |
| **Priority** | Must |
| **Acceptance criteria** | For each status and for a count of 0, the label matches a fixed template |
| **Dependencies** | FR-002 |

### FR-012. Receipt when no Code0 tools were used

| | |
| --- | --- |
| **Description** | If an answer used no Code0 search tools, the line says "No Code0 searches were used for this answer" |
| **User-facing behaviour** | A grey line, with no Details |
| **Priority** | Should |
| **Acceptance criteria** | A greeting such as "Hi" shows this line |
| **Dependencies** | FR-008 |

### FR-013. Failure handling

| | |
| --- | --- |
| **Description** | If a tool errors, its entry is `failed`, with the error message. If the guard cannot finish, for example because it times out, the result is `possibly_incomplete`, with the reason "gap check did not finish". If the receipt cannot be built, the answer still appears |
| **User-facing behaviour** | Amber or red text with the reason. "Receipt unavailable · Retry" if building fails |
| **Priority** | Must |
| **Acceptance criteria** | Fault-injection tests for: a tool error, a guard timeout and a receipt build error. Each shows the stated text, and the answer is never hidden |
| **Dependencies** | FR-008, FR-009 |

### FR-014. Receipts persist with the chat

| | |
| --- | --- |
| **Description** | Reopening a chat shows each answer's original receipt. It is not recomputed against today's code. It is stored wherever Code0 already stores the chat; where that is has not been verified (section 9, Privacy) |
| **User-facing behaviour** | The receipt shows the time it was made |
| **Priority** | Should |
| **Acceptance criteria** | After the window is reloaded, the receipt and its Details are the same as before |
| **Dependencies** | FR-008 |

### FR-015. Copy receipt

| | |
| --- | --- |
| **Description** | "Copy" puts a plain-text version of the line and its Details on the clipboard |
| **User-facing behaviour** | A short "Copied" confirmation |
| **Priority** | Could |
| **Acceptance criteria** | The pasted text contains the scope, the statuses and their reasons |
| **Dependencies** | FR-010 |

### FR-016. Privacy-safe measurement

| | |
| --- | --- |
| **Description** | If measurement is enabled, only the following are recorded: <br>• status values <br>• counts <br>• timings <br>• whether Details was opened <br>No queries, names, paths or code are recorded. The existing telemetry setting is followed. What Code0's telemetry sends today is not shown (O-007); this requirement covers only what this feature adds |
| **User-facing behaviour** | None |
| **Priority** | Should |
| **Acceptance criteria** | An inspection of the measurement payload shows only the listed fields |
| **Dependencies** | Existing telemetry (O-007) |

## 9. Non-functional requirements

Targets marked **(baseline needed)** are proposals to confirm after measuring current behaviour. None are measured values.

| Area | Requirement |
| --- | --- |
| Performance | The guard runs only when a result is 0. It adds at most **300 ms at the 95th percentile** on repositories of up to 10,000 files **(baseline needed)**. Above a time budget, it stops and reports "gap check did not finish" (FR-013) |
| Performance | The receipt appears within **500 ms** of the answer finishing **(baseline needed)**. It never delays the answer itself |
| Reliability | A receipt failure never hides or delays the answer (FR-013) |
| Reliability | Statuses are deterministic: the same scope and code give the same status |
| Security | Names, paths and reasons are escaped before display in the chat view. Details shows file and line only, not file contents |
| Privacy | **Proposed requirements, not verified behaviour.** Storage and transmission boundaries must be checked against Code0 before release (Q-6). <br>• **Local computation:** the guard scan and status rules run on this machine, on the same checkout the search used (O-056). <br>• **Local storage:** the receipt record holds queries, repository names, commits, file paths, line numbers, statuses and counts. It never holds file contents. <br>• **Chat storage:** the record is stored with the chat message. Where Code0 keeps chats, and whether they sync, has not been verified. Organisation admins are documented to see prompts and tool calls (E-026). If chat records leave the machine, text-match locations must stay local. <br>• **Telemetry:** only the fields in FR-016, under the existing telemetry setting. What telemetry sends today is not shown (O-007). <br>• **Model provider:** the status line added to tool replies (FR-007) reaches the agent's model provider, as tool replies and files the agent reads already do (E-032). The receipt line and Details are not sent to the model |
| Usability | The grey line is one line at the default sidebar width, and the amber line is at most two. Status words are fixed and plain. The first five usability sessions must confirm that "no known gaps" is not read as "complete" (M-6) |
| Accessibility | Status is shown by words and an icon, never by colour alone. Text meets WCAG 2.2 AA contrast in light and dark themes. Details opens with Enter and closes with Esc. A screen reader reads the status word first |
| Scalability | Details lists the first 20 calls, then "Show all". Full entries for the first 200 calls, short entries after that; counts are never capped (FR-008 record limit) |
| Compatibility | VS Code 1.90 or later (E-006). Editors that install the VSIX, such as Antigravity, where we tested. All supported agents (E-008), because the receipt is produced by Code0 |
| Error handling | Every error path has a plain message and keeps the answer visible (FR-013) |

## 10. User journey

**Scenario:** Dev wants to change the arguments of `crud.create_user`.

| Step | What happens |
| --- | --- |
| Entry point | Code0 Chat, with the repository open and indexed |
| Initial state | Empty chat, ready for input |
| User action | Dev asks: "Who calls `crud.create_user`? I want to change its arguments." |
| System response | The agent calls reference search. The guard finds the name on 30 lines and no references, so the result is `possibly_incomplete`. The step label says so. The agent reads the files and finds three callers |
| Feedback | The answer lists three callers. An amber receipt reads "1 search possibly incomplete" |
| Successful completion | Dev opens Details, sees why, and accepts the three callers the agent found by reading the files. They change the function and update all three callers |
| Alternative path | The search returns references, is not cut short and has no known limitation, so it is `no_known_gaps`. The receipt is grey. Dev proceeds without opening Details. If the same search had been cut short, the receipt would be amber even with results |
| Failure recovery | The search tool fails. The receipt shows `failed` and the error. Dev retries, or asks the agent to search the files. If the receipt itself cannot be built, the answer still shows, with "Receipt unavailable · Retry" |

## 11. Workflow diagrams

### 11.1 Inside a search tool: status and guard

The checks follow the order of the FR-002 status rules. They run for each repository in the expected set.

```mermaid
flowchart TD
    A["Agent calls a Code0 search tool"] --> X["Build the expected repository set:<br/>named repositories, or Code0's repository list (FR-006)"]
    X --> B{{"Can this repository be searched?"}}
    B -->|"No: not indexed, not on this machine, or indexing failed"| NS["not_searched<br/>reason given"]
    B -->|Yes| C["Run the search over the declared scope"]
    C --> E{{"Did the tool error?"}}
    E -->|Yes| F["failed<br/>error given"]
    E -->|No| T{{"Results cut short?<br/>truncated is true"}}
    T -->|Yes| P1["possibly_incomplete<br/>results cut short"]
    T -->|No| P{{"Search used the index, and the index<br/>is partial or out of date?"}}
    P -->|Yes| P2["possibly_incomplete<br/>index state given"]
    P -->|No| Q{{"Other known limitation?<br/>skipped files, discovery stopped early"}}
    Q -->|Yes| P3["possibly_incomplete<br/>limitation given"]
    Q -->|No| G{{"Result count is 0?"}}
    G -->|No| H["no_known_gaps<br/>results returned"]
    G -->|"Yes: reference, text or symbol search"| I["Guard: scan the same files for the name,<br/>last part of a dotted name, whole word"]
    I --> J{{"Scan finished within its time budget?"}}
    J -->|No| K["possibly_incomplete<br/>gap check did not finish"]
    J -->|Yes| L{{"Text matches found?"}}
    L -->|Yes| M["possibly_incomplete<br/>N unverified text matches"]
    L -->|No| N["no_known_gaps<br/>count 0, text scan also empty"]
```

Every outcome above is returned to the agent with the status in the first line, then the scope and results. The call's status is the most serious status among its repositories (FR-002).

### 11.2 One answer: from tool calls to the receipt

```mermaid
sequenceDiagram
    actor Dev as Developer
    participant UI as Code0 Chat
    participant Agent as Coding agent
    participant Tools as Code0 search tools
    participant Repo as Local checkout

    Dev->>UI: "Who calls crud.create_user?"
    UI->>Agent: Question
    Agent->>Tools: find_references(create_user)
    Tools->>Repo: Reference lookup
    Repo-->>Tools: 0 references
    Tools->>Repo: Guard text scan
    Repo-->>Tools: name found on 30 lines
    Tools-->>Agent: possibly_incomplete (name on 30 lines as text)
    Tools-->>UI: Receipt entry 1
    UI-->>Dev: Step label: "No references found (possibly incomplete)"
    Agent->>Repo: Reads files directly
    Agent-->>UI: Answer: 3 callers
    UI->>UI: Combine entries (FR-009 rules)
    alt Receipt built
        UI-->>Dev: Answer + amber receipt line
    else Receipt build fails
        UI-->>Dev: Answer + "Receipt unavailable · Retry"
    end
```

### 11.3 Combining statuses into one line

```mermaid
flowchart LR
    A["All receipt entries for the answer"] --> B{"Any entries?"}
    B -->|No| Z["Grey: No Code0 searches were used"]
    B -->|Yes| C["Count each status separately:<br/>failed and possibly_incomplete in searches,<br/>not_searched in distinct repositories"]
    C --> D{"Any failed?"}
    D -->|Yes| RED["Red line: scope union and every non-clean count,<br/>failed first"]
    D -->|No| E{"Any possibly_incomplete or not_searched?"}
    E -->|Yes| AMB["Amber line: scope union and every non-clean count"]
    E -->|No| GREY["Grey line: scope union and no known gaps"]
```

## 12. Wireframes

The wireframes show the Code0 Chat panel. Only the receipt and the step labels are new; everything else is today's chat.

### 12.1 Main screen: an answer with no known gaps (success state)

```text
┌─ CodeZero ─────────────────────────────────────────────────┐
│ Git Tree   Chat   Functions   Tasks   Graph                │
├────────────────────────────────────────────────────────────┤
│ You: Who calls get_password_hash?                          │
│                                                            │
│ ▸ Found 4 references to get_password_hash                  │
│                                                            │
│ Four places call it:                                       │
│  1. backend/app/crud.py:12  create_user                    │
│  2. backend/app/crud.py:25  update_user                    │
│  3. backend/app/api/routes/users.py:117                    │
│     update_password_me                                     │
│  4. backend/app/api/routes/private.py:32  create_user      │
│                                                            │
│ ✓ Searched full-stack-fastapi-template @ 1924503           │
│   (working tree) · no known gaps            Details  Copy  │
├────────────────────────────────────────────────────────────┤
│ Ask about this repo…                                  Send │
└────────────────────────────────────────────────────────────┘
```

*Why:* the line is grey and one line long, so a clean result adds almost no noise. "No known gaps" avoids claiming completeness. The four callers are the real ones in the repository; the result shown is what the feature should produce, not something we observed.

### 12.2 Feature entry point: the amber receipt

```text
│ ▸ No references found to create_user (possibly incomplete) │
│ ▸ Read backend/app/core/db.py                              │
│ ▸ Read backend/app/api/routes/users.py                     │
│                                                            │
│ Three places call crud.create_user: db.py:33,              │
│ users.py:68, users.py:158. I found them by reading the     │
│ files, because the reference lookup returned nothing.      │
│                                                            │
│ ⚠ Searched full-stack-fastapi-template @ 1924503           │
│   (working tree) · 1 search possibly incomplete            │
│                                             Details  Copy  │
```

*Why:* the amber line sits where the eye ends after reading the answer. The words come first and the icon second, so colour is not the only signal.

### 12.3 Primary workflow: step labels during the turn

```text
│ ▸ Searching for references to create_user…        ◌        │
│ ▸ No references found to create_user (possibly incomplete) │
│ ▸ Read backend/app/core/db.py                              │
│ ▸ Writing answer…                                 ◌        │
```

*Why:* the label states the result, not just the action, which corrects O-036.

### 12.4 Detailed interaction: Details opened

```text
│ ⚠ Searched full-stack-fastapi-template @ 1924503           │
│   (working tree) · 1 search possibly incomplete   Hide  ×  │
│ ┌────────────────────────────────────────────────────────┐ │
│ │ 1  Reference search · "create_user"                    │ │
│ │    Scope: full-stack-fastapi-template, master,         │ │
│ │           working tree incl. uncommitted changes,      │ │
│ │           full checkout · excluded: none known         │ │
│ │    ⚠ Possibly incomplete: name appears on 30 lines as  │ │
│ │      text; no references found                         │ │
│ │    Unverified text matches (may include comments and   │ │
│ │    other functions with the same name):  Show 30       │ │
│ │                                                        │ │
│ │ 2  Repository list                                     │ │
│ │    ✓ No known gaps · 1 repository indexed @ 1924503    │ │
│ └────────────────────────────────────────────────────────┘ │
│   Receipt made 21 Dec 2026, 10:42                          │
```

*Why:* a Lead can check exactly what was searched without re-running anything. Text matches are labelled as unverified (FR-005).

### 12.5 Empty state: no Code0 searches used

```text
│ You: Hi                                                    │
│ Hello! What would you like to know about this repository?  │
│ · No Code0 searches were used for this answer              │
```

*Why:* a missing receipt could otherwise be read as "everything checked".

### 12.6 Loading state

```text
│ Three places call crud.create_user: …                      │
│ ◌ Preparing receipt…                                       │
```

*Why:* the answer is shown at once. The receipt follows and never delays it (NFR Performance).

### 12.7 Error states

```text
│ ✕ Searched full-stack-fastapi-template @ 1924503           │
│   · 1 search failed: index service unavailable    Details  │
```

```text
│ Three places call crud.create_user: …                      │
│ ⚠ Receipt unavailable                              Retry   │
```

```text
│ ⚠ Searched full-stack-fastapi-template @ 1924503           │
│   · 1 search possibly incomplete: gap check did not finish │
```

*Why:* each failure says what failed, in words. The answer stays visible (FR-013).

### 12.8 Not-searched state

```text
│ ⚠ Searched full-stack-fastapi-template @ 1924503           │
│   · 1 repository not searched (billing-api: not indexed)   │
│                                    Details  Index it  Copy │
```

*Why:* this answers Frigga's own advice to check which repositories were searched (E-016) before the user has to ask. "Index it" uses the existing add flow and its sharing notice (O-042). The repository name `billing-api` is illustrative.

## 13. Technical considerations

Code0's internal code was not inspected: its licence forbids reverse engineering. This section separates what we **observed** from what we **propose**. It does not describe how Code0 is built inside.

### Existing, observed

| Component | What we saw | Evidence |
| --- | --- | --- |
| Search tool replies | JSON with `symbol`, `count`, `references`, `truncated`, `note` and `source` | O-022, O-066 |
| `notSearched` | A list with a reason, returned when no repository was named | O-055 |
| Index record | Status, indexed commit, time, file and symbol counts, last error | O-052 |
| Local search | Reference search reads the local checkout. Frigga's servers hold no source for editor-indexed repositories | O-056 |
| Step labels | Collapsed rows in the chat, one per tool call. Expanded, each shows the raw request and reply | O-036, O-075 |
| Telemetry | One record sent per turn; its content is not shown | O-007 |

### Proposed

| Component | Input | Output |
| --- | --- | --- |
| Scope builder (FR-001) | Tool request, index record, Git state | Scope object |
| Zero-result guard (FR-003, FR-004) | Name, scope, time budget | Text-match count and locations, or a timeout |
| Expected-set builder (FR-006) | Named repositories, or Code0's repository list | Expected repositories; whether discovery stopped early |
| Status assigner (FR-002) | Tool result, `truncated` flag, index state, known limitations, guard result, availability | Status and reason per repository, and the call's status |
| Receipt recorder (FR-008) | Each tool reply in a turn | A receipt record stored with the message |
| Receipt renderer (FR-009 to FR-012) | Receipt record | Line, Details, step labels |

**Proposed data structure for one receipt entry:**

```json
{
  "tool": "find_references",
  "query": "create_user",
  "scope": {
    "repositories": [
      {
        "name": "fastapi/full-stack-fastapi-template",
        "branch": "master",
        "commit": "1924503",
        "state": "working_tree_including_uncommitted",
        "fileSet": "full_checkout",
        "indexState": "not_used",
        "exclusions": [],
        "coverageLimitations": [],
        "status": "possibly_incomplete"
      }
    ]
  },
  "status": "possibly_incomplete",
  "reason": "name appears on 30 lines as text; no references found",
  "guardWord": "create_user",
  "truncated": false,
  "resultCount": 0,
  "unverifiedTextMatches": 30,
  "durationMs": 0,
  "entryForm": "full",
  "createdAt": "2026-12-21T10:42:00+05:30"
}
```

The values are illustrative. `durationMs` would be measured. `entryForm` is `full` or `short` (FR-008 record limit). `indexState` is `not_used` here because today's reference search names the local checkout as its source (O-022).

| Topic | Notes |
| --- | --- |
| Reuse | The `notSearched` logic, the index record, the `source` field and the existing step labels |
| Integration points | The search tools' reply format, which both agents and the chat read; the chat renderer; message storage |
| Dependencies | Access to the same local checkout the search used. Git branch and commit. The index record |
| Limitations | The guard catches only one kind of gap: a zero that contradicts the text. It cannot find callers that are invisible as text, such as names built at run time. That is why the clean status is "no known gaps" |
| Privacy | Proposed: computing is local, and measurement sends counts and statuses only (FR-016). Storage and transmission boundaries are listed in section 9 and must be verified (Q-6). Details shows file and line positions the user can already open |
| Security | Displayed names and paths are escaped. No code content is placed in the receipt |
| Root cause of the wrong zero | Unknown. Ruled out: Antigravity (O-058) and the space in the folder path (O-066). Not ruled out: Windows, and which copy of the repository was searched when two copies share a name (O-066) |

## 14. Implementation milestones

Effort assumes one or two engineers and a part-time designer. These are estimates, not commitments.

| Phase | Work | Depends on | Estimated effort |
| --- | --- | --- | --- |
| 1. Validation | Reproduce the wrong zero on Windows, macOS and Linux. Five short interviews with Code0 users about how they check "nothing found". Five usability sessions with the wireframes, testing whether "no known gaps" is read as "complete". Build a small benchmark: three repositories with hand-checked references | Access to users | 1 week |
| 2. Product and technical design | Final status words and labels. Reply format with backward compatibility for agents. Time budget for the guard. Receipt storage and record limits. Confirm what sets `truncated` (Q-5). Verify where chats are stored and what telemetry sends (Q-6) | Phase 1 | 1 week |
| 3. MVP development | FR-001 to FR-011 and FR-013 | Phase 2 | 2 to 3 weeks |
| 4. Testing | Unit tests per status. Fault injection (FR-013). Benchmark run. Accessibility check. Tests with each supported agent | Phase 3 | 1 week, overlapping phase 3 |
| 5. Internal rollout | Behind a setting, for Frigga's own team, for two weeks. Watch the false-alarm rate and added time | Phase 4 | 2 weeks |
| 6. Wider rollout | On by default in a minor release, with a release note explaining the statuses | Phase 5 guardrails met | 1 release |
| 7. Measurement and iteration | Review the metrics after 4 weeks. Add FR-012, FR-014 and FR-015 if not shipped. Start the Proposal 2 and 3 work that reuses the receipt | Phase 6 | Ongoing |

## 15. Success metrics

No product-wide baselines exist. The only baselines are from our experiments, and they are labelled as such.

| ID | Type | Definition | Measurement method | Why it matters | Direction | Proposed target |
| --- | --- | --- | --- | --- | --- | --- |
| M-1 | **Primary** | **Silent-gap rate:** share of search results with a detectable gap (a zero that contradicts the text, a result cut short, a partial or out-of-date index, or a requested scope not searched) that are returned without a non-clean status | Benchmark runs before and after. Guard logs in internal rollout | It is the problem itself: gaps the person cannot see | Down | **0**, since it is a rule, not a preference. *Observed baseline, our experiments only, wrong zeros only:* 7 of 7 wrong zeros were returned with no gap status (O-066). No baseline exists for the other kinds of gap |
| M-2 | Supporting | **False-alarm rate:** share of `possibly_incomplete` results where the benchmark shows nothing was in fact missing | Benchmark | Too many false alarms teach users to ignore amber | Down | Set after phase 1 **(baseline needed)** |
| M-3 | Adoption | Share of answers using Code0's tools that show a receipt | Measurement (FR-016) | The feature only helps if it appears | Up | 99% or more |
| M-4 | Engagement | Share of amber receipts where Details is opened | Measurement (FR-016) | Shows whether people act on gaps | Up | Set after internal rollout **(baseline needed)** |
| M-5 | Engagement | Coverage follow-up questions ("what did you search?") per 100 answers | Usability sessions and opt-in research. Chat text is not collected | Fewer should be needed | Down | Set after phase 1 **(baseline needed)** |
| M-6 | User experience | Task success: from the screen alone, the participant can say what was searched and whether there was a known gap. The participant does not describe "no known gaps" as "complete" | Five usability sessions in phase 1, five after release | OBJ-2 | Up | 4 of 5 participants, as a proposed bar for a small study |
| M-7 | Reliability | Share of answers where the receipt failed to build | Measurement | The receipt must be dependable | Down | Under 0.5% **(baseline needed)** |
| M-8 | Reliability | Share of guard runs that hit the time budget | Measurement | Frequent timeouts would make the guard useless on large repositories | Down | Set after phase 1 **(baseline needed)** |
| M-9 | Guardrail | Added time at the 95th percentile per zero-result search | Measurement | Must not slow work | Stay low | 300 ms or less **(baseline needed)** |
| M-10 | Guardrail | Share of all answers with an amber receipt | Measurement | A very high share would cause notice fatigue | Watch | Investigate if above an agreed level after internal rollout |

## 16. Acceptance criteria

| ID | Criterion | Requirement |
| --- | --- | --- |
| AC-01 | On `fastapi/full-stack-fastapi-template` at `1924503`, if reference search finds no references for `create_user`, it returns `possibly_incomplete` with a text-match count greater than 0 | FR-003 |
| AC-02 | Reference search for a name that appears nowhere in scope returns `no_known_gaps` and a count of 0 | FR-003 |
| AC-03 | No guard text match ever appears in `references` | FR-005 |
| AC-04 | The X7 `send_sms` question gives the same `not_searched` list with and without a named repository | FR-006 |
| AC-05 | An answer with three `no_known_gaps` calls shows a grey line with "no known gaps", and never the word "complete" | FR-009, FR-002 |
| AC-06 | An answer with one `no_known_gaps` call and one `possibly_incomplete` call shows an amber line with "1 search possibly incomplete" | FR-009 |
| AC-07 | An answer where a later call succeeds after an earlier `possibly_incomplete` call still shows the earlier gap | FR-009 rule 4 |
| AC-08 | An answer that searched two commits of one repository lists both | FR-009 rule 3 |
| AC-09 | An answer with `failed`, `possibly_incomplete` and `not_searched` calls shows a red line with all three counts, failed first. Details shows the status of every call | FR-009 rules 1 and 2 |
| AC-10 | Details lists every call in order, opens with Enter and closes with Esc | FR-010 |
| AC-11 | A search with 0 results never shows "Found uses of" | FR-011 |
| AC-12 | A tool error, a guard timeout and a receipt build error each show their stated text, and the answer is still visible | FR-013 |
| AC-13 | After a window reload, a receipt and its Details are unchanged | FR-014 |
| AC-14 | The measurement payload contains only the fields listed in FR-016 | FR-016 |
| AC-15 | The status is announced by a screen reader, and is readable in high-contrast themes without colour | NFR Accessibility |
| AC-16 | **Positive but cut short:** a seeded search that returns results with `truncated: true` is `possibly_incomplete`, with "Results cut short: showing N". Its step label ends "(cut short)" and the receipt is amber | FR-002 rule 3, FR-011 |
| AC-17 | **Partial index:** with the index record showing an unfinished index or a last error, an index-based search that returns results is `possibly_incomplete` and names the index state. The same search on a complete index, with no other limitation, is `no_known_gaps` | FR-002 rule 4 |
| AC-18 | **Symbol search, zero results:** a seeded name that has no definition but appears as text is `possibly_incomplete`, with "no symbol found; name appears on N lines as text". A name absent from the scope is `no_known_gaps` with a count of 0, and the reason says a text scan also found nothing. A forced scan timeout gives `possibly_incomplete`, "gap check did not finish" | FR-004 |
| AC-19 | **Qualified names:** queries `create_user`, `crud.create_user` and `app.crud.create_user` all guard on the word `create_user`. The reason names both the query and the word. On `1924503` each gives the same text-match count | FR-003 |
| AC-20 | **Known exclusions and limitations:** in a seeded repository, a name that appears only in an ignored file gives `no_known_gaps`, and the exclusion is listed in the scope. A name in a file skipped after a parse error gives `possibly_incomplete`, naming the skipped file | FR-001, FR-002 rule 5 |
| AC-21 | **Repository and working-tree changes:** (a) an index-based search when the checked-out commit differs from the indexed commit is `possibly_incomplete`, naming both commits; (b) the same when uncommitted changes exist that the index does not include; (c) if the commit changes between two calls in one answer, the receipt lists both states; (d) after a reload, the receipt still shows the original state (AC-13) | FR-002 rule 4, FR-009 rule 3, FR-014 |
| AC-22 | **Record limit:** an answer with 250 seeded calls stores 250 entries, 200 full and 50 short. The line's counts include all 250 calls. Details and Copy show the short-form notice. No call is missing | FR-008, FR-010, FR-015 |
| AC-23 | **Organisation-wide expected set:** with three repositories in Code0's repository list and one not indexed, the line reads "2 of 3 repositories known to Code0" and "1 repository not searched". No repository outside the list is mentioned. With discovery forced to stop early, the reply says so and the status is `possibly_incomplete` | FR-006, FR-002 rule 5 |

## 17. Risks and open questions

| ID | Risk or question | Type | Mitigation or next step |
| --- | --- | --- | --- |
| R-1 | Notice fatigue: amber everywhere is ignored | Product | M-2 and M-10; the guard fires only on contradictions; grey stays one line |
| R-2 | "No known gaps" may still be read as "complete" | Design | Test in phase 1 (M-6). Change the words if needed |
| R-3 | The guard is slow on large repositories | Technical | Run it only on zeros, give it a time budget, and report timeouts honestly (FR-013) |
| R-4 | Agents may ignore the status | Technical | The receipt is produced by Code0, so the person sees it whatever the agent writes |
| R-5 | Changing the reply format breaks agents or prompts that parse it | Technical | Add fields; do not rename existing ones. Test with each supported agent in phase 4 |
| R-6 | Our evidence comes from one repository on one Windows computer | Evidence | Phase 1 reproduces the wrong zero on other systems and repositories |
| R-7 | Marking cut-short and partial-index results as possibly incomplete makes amber more common | Product | Watch M-2 and M-10 in internal rollout. Do not weaken the rule; improve the wording or the underlying limit instead |
| Q-1 | What causes the wrong zero, and does it occur on macOS and Linux? | Technical | Phase 1 |
| Q-2 | When two copies of a repository share a name, which copy is searched? | Technical | Phase 1; show it in the scope (FR-001) |
| Q-3 | Should the receipt be on by default for all users, or only after onboarding? | Product | Decide after internal rollout |
| Q-4 | Should a team be able to export receipts for audit? | Product | Future scope |
| Q-5 | What sets the `truncated` field today, and is it reliable? | Technical | Phase 2; FR-002 rule 3 depends on it |
| Q-6 | Where does Code0 store chats, do they sync, and what does its telemetry send? | Privacy | Phase 2, before the privacy requirements in section 9 are signed off |

## 18. Future scope

| Initial release (MVP) | Later |
| --- | --- |
| Scope and status on reference, text and symbol search, and the repository overview | Route list: report route-like decorators that could not be read (OPP-05) |
| Guard for reference, text and symbol search | Coverage for inferred cross-repository links |
| Receipt line, Details, status-aware labels, failure handling | Receipt in the Graph, with unresolved-import counts (Proposal 2) |
| `notSearched` on every path | Receipt as the "Based on" block of the approval screen (Proposal 3) |
| | Copy and export of receipts; team-level audit |
| | A public benchmark of search coverage, in the style of Vörr's coverage reporting (E-017) |
