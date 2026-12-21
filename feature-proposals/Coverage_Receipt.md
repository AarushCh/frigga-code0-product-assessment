# Feature Proposal 1: Coverage Receipt

Assessment item S4, proposal 1 of 3. Built from opportunities OPP-01, OPP-02 and part of OPP-05 in [Product_Opportunities.md](../product-strategy/Product_Opportunities.md). Evidence IDs refer to the [Evidence Register](../evidence/Evidence_Register.md). This proposal is developed further in the PRD.

## 1. Feature identity

| | |
| --- | --- |
| **Name** | Coverage Receipt |
| **One-line proposition** | Every answer built on Code0 (CodeZero)'s tools states the scope it searched and flags any known gap, so that "nothing found" is never mistaken for "nothing exists". |
| **Priority** | High: the top two opportunities, with the strongest evidence |
| **Target release scope** | MVP in one minor release: a zero-result guard in reference and text search, and one coverage line under each answer. Routes and the graph join in a later release |

## 2. Problem statement

Developers ask Code0 "who uses this?" before they change, delete or rename code. Code0 answers with its own tools, and the coding agent builds the answer on top of them.

In our experiments, Code0's reference search returned **0 for functions that are used, in all 7 calls we made**. This happened with and without an index, in two editors and in two folders, but on one Windows computer and one repository (O-022 to O-066). We do not know how often this happens for other users. What matters for this proposal is that, when it happened, nothing in the result showed it. The reply looked like a normal, complete result. It named "this machine's checkout" as its source, and the chat labelled the step "Found uses of `create_user`" (O-036). The route list was also short by 5 of 23 routes, all administrator-only, and gave the shorter count without comment (O-048, O-049).

Code0 records what it searched: the repository, commit, index status and last error (O-052). On one path it even lists what was not searched (O-055). **The person can see part of it, but not by default.** Expanding a collapsed step in the chat shows the raw reply, including the count and source (O-075, `X1-2.png`). Above it, the label can still say "Found uses of" for a count of 0 (O-036), and the reply carries no coverage status. Otherwise the person learns what was searched only when the agent chooses to pass it on, and the agents did so inconsistently:

- One answer said plainly that nothing was indexed (O-034).
- Another implied the repository was indexed when it was not (O-035).
- Several gave full coverage only when asked (O-024, O-025).

The final answers were correct because the agent distrusted the zeros and read the files itself (O-051, O-066). That safeguard belongs to the agent, not to Code0. Frigga's own guide tells users to ask what was searched before trusting "nothing calls this" (E-016). Code0 could answer that question without being asked.

## 3. Target users

| User | When they meet the problem |
| --- | --- |
| Developer changing shared code | Asks who calls a function, route or table before editing or deleting it |
| Developer new to a codebase | Cannot tell an incomplete answer from a complete one, and does not yet know which follow-up questions to ask |
| Lead or reviewer | Checks someone else's answer or plan, and needs to know what it rests on |
| The coding agent | Receives the tool result. Today it must spot a wrong zero by itself |

These users are taken from Frigga's own positioning (developers and the leads who review their changes) and from our sessions. No Code0 users were interviewed.

## 4. Current experience

1. The developer asks: "Which routes depend on `get_current_user`?"
2. Code0's reference search returns `"count": 0`. The chat shows a collapsed step: "Found uses of `get_current_user`".
3. With a capable agent, the agent notices the contradiction, searches the files and answers correctly. With a less careful agent, the zero may reach the answer.
4. The answer may or may not say that a tool returned nothing. It may or may not say what was searched.
5. A careful developer asks: "What did you search?" A new developer does not know to ask.

**Where the friction is:** in steps 2 and 4. The tool hides a possible failure, and the answer does not say what it was based on.

## 5. Proposed solution

There are two parts. The first protects the result; the second shows it to the person.

**Part A: zero-result guard and status, inside Code0's search tools.**

Before a reference search returns 0, it scans the same files for the name as plain text. A text search that returns 0 is re-checked the same way with a direct scan. If the name appears but no reference was found, the result carries the status `possibly_incomplete`, with the number of text matches. **Text matches are supporting evidence only.** They are counted and can be listed as "unverified text matches", but they are never reported as references or callers. Text includes comments, strings and other functions with the same name (E-013).

Every search result states its **declared scope**: the repositories searched, the branch and commit (or "working tree, including uncommitted changes"), the file set (indexed files or the full checkout), and any known exclusions such as ignored files or skipped file types. A status describes the result **within that scope only**:

| Status | Meaning |
| --- | --- |
| `no_known_gaps` | The search ran over its declared scope, and no check found a gap. **It does not mean complete:** a search cannot prove that nothing outside its method exists, such as calls made through names built at runtime |
| `possibly_incomplete` | The search ran, but a check found a sign of missing results, such as text matches with no references. A reason is given |
| `not_searched` | Part of the requested scope was not searched, for example a repository that is not indexed or not on this machine. A reason is given |
| `failed` | The tool returned an error. The error is given |

`not_searched` extends the existing `notSearched` field (O-055) so that it applies on every path, not just one. In a later release, the route list does the same for route-like decorators it could not read (OPP-05).

**Part B: the coverage line, under each answer.** Code0, not the agent, adds one line under any answer that used its tools:

```text
Searched full-stack-fastapi-template @ 1924503 (indexed 2 min ago) · 1 search possibly incomplete  [details]
```

**How statuses combine in one answer.** An answer often uses several tool calls. The line is built with these rules:

1. **The colour follows the most serious status.** The order is `failed`, then `possibly_incomplete`, then `not_searched`, then `no_known_gaps`. The line is grey only if every call is `no_known_gaps`. The PRD (FR-009) gives the reason for this order. A result that was cut short, or that came from a partial or out-of-date index, is never `no_known_gaps`, even with results (PRD FR-002).
2. **Gaps are counted, not merged away.** The line names each non-clean status with its count. For example: "2 searches possibly incomplete · 1 repository not searched".
3. **The scope is the union of the calls' scopes.** Each repository is shown once, with the commit or working-tree state actually searched. If two calls searched different commits of one repository, both are shown.
4. **A later call does not erase an earlier gap.** If the agent recovers by other means, it can say so in its answer, but the line still records the gap.
5. **No Code0 tool calls, no receipt.** The line says "No Code0 searches were used for this answer", rather than nothing.

"Details" lists each tool call with its declared scope, status and reason.

The chat's step labels follow the status. For example: "No references found (possibly incomplete)", not "Found uses of".

## 6. User workflow

1. Priya, an illustrative developer (not a real user), opens the repository and asks: "Who calls `crud.create_user`? I want to change its arguments."
2. The agent calls reference search. The guard finds the name on 30 lines of the checkout, but no references, and returns `possibly_incomplete`, giving the reason "name appears in 30 places as text; reference lookup found none". The 30 lines are not presented as callers.
3. The step label reads: "No references found (possibly incomplete)". The agent, told directly by the tool, reads the files and finds three callers.
4. The answer lists the three callers and, in the agent's own words, says it found them by reading files. Under it, an amber coverage line reads: "Searched full-stack-fastapi-template @ 1924503 (working tree) · 1 search possibly incomplete".
5. Priya opens Details and sees the two tool calls and their status. They trust the three callers, because they can see how they were found.
6. If Code0's team fixes the root cause, the same question later shows a grey line: "Searched full-stack-fastapi-template @ 1924503 (working tree) · no known gaps".

## 7. Expected benefits

| For | Benefit |
| --- | --- |
| Individual developers | They can judge an answer at a glance, without knowing which follow-up questions to ask. Wrong "nothing uses this" results become visible before a deletion or a breaking change |
| Engineering teams | A reviewer can see what an answer or plan rested on. Answers become consistent whichever agent a teammate uses |
| CodeZero | Failures in its own tools, such as the wrong zero, become visible and measurable instead of silent. The safeguard moves from the agent into the product |
| Frigga's positioning | Code0 is sold as the context layer that makes agents better informed (E-009). Showing coverage turns that into something a buyer can see. It reuses a pattern Frigga already ships in Vörr (E-017) |

## 8. Technical considerations

| Topic | Notes |
| --- | --- |
| Required components | A status field and reason in each search tool's reply. A text-count fallback check. Per-turn collection of tool statuses in the chat. A coverage line and details view in the chat. Status-aware step labels |
| Dependencies | The existing `notSearched` field and index record (O-052, O-055). The local checkout that searches already read (O-056) |
| Integration points | The reference, text, symbol and route tools; the chat renderer; the tool reply that the agent reads |
| Data requirements | Proposed: no new data leaves the machine. This is a requirement to verify, not today's behaviour: where Code0 stores chats and what its telemetry sends are not known (PRD section 9). The repository name, commit and index age are already in the index record. The text count is computed locally |
| Technical challenges | Keeping the guard fast on large repositories: limit it to zero results and to the searched scope. Wording that is cautious without being alarming. Finding the root cause of the wrong zero, which is not Antigravity and not the space in the folder path (O-058, O-066); Windows remains possible |
| Privacy and security | The coverage line shows only what the user can already see in their editor. If the details are logged for metrics, they should contain counts and status values only, not code or names. Code0 already sends a telemetry record each turn (O-007) |

Code0's internal code was not inspected (its licence forbids reverse engineering). These notes rely on its visible replies and documents.

## 9. Success metrics

These are proposed measures, not results. Targets should be set after a baseline is measured.

| Type | Metric |
| --- | --- |
| Primary | **Wrong-zero rate**: the share of zero results, on a set of benchmark repositories with known answers, where the name is in fact used. **Observed baseline, our experiments only:** 7 of 7 calls, one repository, one Windows computer. It is not a product-wide rate |
| Supporting | Share of answers with at least one gap where the line was amber or red (red when a search failed; PRD FR-009). **Proposed threshold:** 100%, since this is a rule, not a preference |
| Supporting | Number of follow-up questions about coverage ("what did you search?"), per 100 answers. It should fall |
| Adoption | Share of answers where Details is opened, especially when the line is amber |
| User experience | Five short usability sessions: can a new user say, from the screen alone, what an answer was based on? |
| Guardrail | Time added per search by the guard |
| Guardrail | Share of `possibly_incomplete` results where, on the benchmark, nothing was in fact missing (false alarms) |

## 10. Risks and limitations

- **Notice fatigue.** An amber line on every answer would be ignored. The line must be quiet when there are no known gaps, and the guard must fire only on real contradictions.
- **False reassurance.** A grey line could be read as "complete". The wording `no known gaps` and the declared scope are there to prevent this, and the usability sessions should test it.
- **Text matches are not references.** They include comments and same-named functions (E-013). They are supporting evidence for a gap, never verified callers.
- **It does not fix the root cause.** It makes the wrong zero visible. A separate fix is still needed.
- **Agents may still misreport.** The coverage line comes from Code0, so it stays correct even if the agent's prose is not.
- **Open questions:**
  - Why does reference search return 0 on this machine?
  - Does the problem occur on macOS and Linux?
  - Should the coverage line also appear on plans? (See Proposal 3.)

## 11. MVP scope

| In the MVP | Later |
| --- | --- |
| Zero-result guard for reference, text and symbol search (added to the MVP in PRD v1.1) | Coverage for the repository overview |
| `status`, reason and declared scope on every search reply; `not_searched` on every path | Coverage for cross-repository searches and inferred links |
| One coverage line under each answer, with Details | Coverage line on plans (Proposal 3) and in the Graph (Proposal 2) |
| Step labels that follow the status; the combining rules above | Unread-route count in the route list (OPP-05) |
| | An internal benchmark set of repositories with known answers |
