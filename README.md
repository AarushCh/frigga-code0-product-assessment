# Code0 — Product Management Assessment

**Understanding the developer experience. Identifying real friction. Designing evidence-based product improvements.**

An independent product assessment of Code0 (CodeZero), a VS Code extension by Frigga Cloud Labs, prepared by Ch Aarush Udbhav as part of an application for Frigga Cloud Labs' Product Management Internship.

> **Independent work.** This is not an official Frigga Cloud Labs repository. It has not been reviewed or endorsed by Frigga, and it contains no Code0 source code. Code0 and Frigga Cloud Labs are the names of their owners. All findings come from my own testing of the public release (version 2.3.5) and from Frigga's public documentation.

**Start here:** [the full assessment as one PDF](assessment/Ch_Aarush_Udbhav_Code0_PM_Assessment.pdf) (60 pages). It is the version submitted to Frigga. The Markdown files in this repository are readable copies of the same documents.

---

## About Code0

Code0 helps developers and AI coding agents understand a codebase before changing it. It indexes the repositories a team adds, answers questions in a chat, draws the code as a graph, and puts larger changes through a plan that a person must approve. Code0 supplies the context: the code map, relationships and plans. A coding agent, such as Claude Code, Codex, Copilot or Cursor, does the work.

## Executive summary

During controlled exploration of one public repository, **every final answer was correct**. However, that was the work of the coding agent inside Code0, which checked the source files itself. **Several of Code0's own search tools returned incomplete results without a visible warning:**

| What I checked | What Code0's tool returned | Evidence |
| --- | --- | --- |
| Reference search for functions that are used | `count: 0` in all 7 calls, across two editors and two folder paths | O-022 to O-066 |
| List of API routes | 18 of 23 routes. The 5 it missed are all administrator-only | O-048, O-049 |
| File-level import graph | 111 links where a script counts 318. 7 of the 111 point at the wrong file | O-062, O-064, O-072 |

The raw tool reply can be opened from a collapsed step in the chat, and it shows the count and source (O-075). However, it is hidden by default, the label above it can say "Found uses of" for a count of 0, and nothing marks a zero as possibly wrong.

**Product strategy:** improve the reliability, transparency and trustworthiness of the information Code0 already gives developers. In short, make what Code0 already knows about each search consistent, accurate and visible by default.

These results come from one repository, one Windows computer and one tester. They show that the problem can happen, not how often it happens to other Code0 users.

## Assessment deliverables

| # | Deliverable | Document |
| --- | --- | --- |
| 1 | Product experience report | [Product_Experience_Report.md](product-experience/Product_Experience_Report.md) |
| 2 | Selected GitHub repository, and how it was explored | [Repository_Selection.md](product-experience/Repository_Selection.md), [Repository_Exploration.md](product-experience/Repository_Exploration.md) |
| 3 | 13 product improvement opportunities, prioritised by impact and feasibility | [Product_Opportunities.md](product-strategy/Product_Opportunities.md) |
| 4 | Three feature proposals | [Coverage Receipt](feature-proposals/Coverage_Receipt.md), [Reliable Dependents](feature-proposals/Reliable_Dependents.md), [Approval Brief](feature-proposals/Approval_Brief.md) |
| 5 | Complete product requirements document (PRD) | [Product_Requirements_Document.md](prd/Product_Requirements_Document.md) |
| 6 | Four Code0 usage and learning examples | [Code0_Usage_Reflection.md](product-reflection/Code0_Usage_Reflection.md) |
| — | Supporting evidence | [Evidence summary](evidence/Evidence_Summary.md), [Evidence Register](evidence/Evidence_Register.md), [Capability Audit](product-experience/Capability_Audit.md), [screenshots](evidence/screenshots/), [sources](references/Sources.md) |

## Featured proposals

The 13 opportunities were scored on user impact, frequency, reach, technical feasibility, confidence and effort. Four came out High. The three proposals below cover all four.

### 1. Coverage Receipt — the PRD feature

Every answer built on Code0's tools states the scope it searched and flags any known gap, so that "nothing found" is never mistaken for "nothing exists". A guard inside the search tools catches suspicious zeros. One line under each answer then shows what was searched and any known limits of the search.

*Opportunities OPP-01 and OPP-02, with part of OPP-05.*

### 2. Reliable Dependents

The Code Graph follows the import styles real projects use, such as Python package imports and TypeScript path shortcuts. It also says how many links it could not resolve, so that "nothing here imports it" is true when it appears.

*Opportunity OPP-04, with the import parts of OPP-07.*

### 3. Approval Brief

Before anyone presses Approve, the screen shows what the plan rests on, every caution the plan itself raises, what approval will let the agent do, and which conversation the plan came from.

*Opportunity OPP-03, with OPP-11.*

### Why Coverage Receipt was chosen for the PRD

- **It has the strongest evidence:** a wrong zero in 7 of 7 calls.
- **It builds on what Code0 already records:** the repository, commit, index status, last error and, on one path, a "not searched" list (O-052, O-055).
- **It is the foundation for the other proposals:** Approval Brief reuses the same coverage data at the moment of approval.

## PRD highlights

The [PRD](prd/Product_Requirements_Document.md) specifies Coverage Receipt in full:

| Area | Content |
| --- | --- |
| Functional requirements | 16 (FR-001 to FR-016), including ordered status rules, a symbol-search guard and a defined expected repository set |
| Acceptance criteria | 23 (AC-01 to AC-23) |
| Workflow diagrams | 3 Mermaid diagrams, also available as [separate source files](prd/diagrams/) |
| Wireframes | 8 states: success, amber receipt, step labels, details, empty, loading, error and not-searched |
| Delivery | Implementation milestones in 7 phases, from validation to measurement |
| Measurement | Success metrics with a primary metric, supporting metrics and guardrails. Targets with no baseline yet are labelled as needing one |
| Trust | Security and privacy requirements, split into local computation, local storage, chat storage, telemetry and the model provider. All are stated as proposed requirements to verify, not as current behaviour |

## Repository explored

The public repository [fastapi/full-stack-fastapi-template](https://github.com/fastapi/full-stack-fastapi-template), branch `master`, commit `19245037d83a87900fa78a23940a315cc98c8cc4`.

It was chosen because it has a FastAPI backend, a PostgreSQL database and a React frontend in one repository. That made it possible to work out the correct answer to every test question in advance. **It is the public repository I explored, not my own work.** It is not copied or forked here, and it was not modified.

## Methodology and limitations

- **Product:** Code0 2.3.5, tested on 20 and 21 December 2026.
- **Editors:** most sessions ran in Antigravity IDE. Control checks ran in VS Code.
- **Environment:** one public repository on one Windows computer.
- **Verification:** before Code0 was asked, the correct answers were worked out from the source code. Two small scripts in [`tools/`](tools/) helped with this. Each Code0 answer was then compared with those answers.
- **Scope:** only one repository was indexed, so cross-repository behaviour was not tested. Several capabilities were not tested; the [Capability Audit](product-experience/Capability_Audit.md) lists which.
- **Users:** no Code0 users were interviewed. The PRD proposes interviews as its first validation step.
- **Claims:** no claim is made about Code0's performance in general. Every claim carries an evidence ID and states its limits. Proposed targets are labelled as proposals.

## Learning outcomes

The [usage reflection](product-reflection/Code0_Usage_Reflection.md) gives four worked examples. Each one taught a practical lesson:

1. **Know a change's full reach before approving it.** Planning a rename across the stack showed that a detailed plan is not necessarily a fully informed one: check what it was based on before approving it.
2. **Trace dependencies that are not obvious from a search.** FastAPI's dependency injection hides which routes need a login.
3. **Tell same-named functions apart.** Finding a name in the code is not the same as finding a real reference.
4. **Know what a dependency graph can and cannot show.** A graph is a starting point, and its links still need checking against the code.

## Reproducing the checks

[`tools/`](tools/) contains the two verification scripts used in the assessment, with their tests. They only read files and never change the repository they inspect. They are assessment utilities, not Code0 code. See [tools/README.md](tools/README.md) for how to run them.

## AI-assistance disclosure

Claude Code assisted with repository analysis, supporting verification scripts, research organisation, and document drafting. ChatGPT assisted with critical review of product findings and documents, and drafting of learning-reflection text.

I personally conducted the Code0 product exploration, reviewed the findings and supporting evidence, made the product decisions, and take responsibility for the final submission.

## About the author

**Ch Aarush Udbhav** — B.Tech Computer Science and Engineering student.
GitHub: [@AarushCh](https://github.com/AarushCh)

See [LICENSE-NOTE.md](LICENSE-NOTE.md) for terms of use.
