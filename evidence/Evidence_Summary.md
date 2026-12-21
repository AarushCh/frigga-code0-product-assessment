# Evidence summary

Every claim about Code0 (CodeZero) in this assessment carries an evidence ID. This page explains the IDs and what is published.

## Evidence IDs

| Prefix | Meaning | Where |
| --- | --- | --- |
| **O-** (O-001 to O-075) | **Observed** in my own Code0 sessions: on screen, in Code0's output log, or in the coding agent's local record of the session | [Evidence_Register.md](Evidence_Register.md) |
| **E-** (E-001 to E-037) | **Documented** by Frigga, or from another public source. These rows show what Code0 is meant to do. Only an O- row shows what it did | [Evidence_Register.md](Evidence_Register.md) |
| **D-** (D1 to D7) | Places where Frigga's own documents **disagree** | [Evidence_Register.md](Evidence_Register.md) |
| **K-** (K1 to K8) | **Correct answers** for the exploration repository, worked out from its source code before Code0 was asked | [Repository_Exploration.md](../product-experience/Repository_Exploration.md) |

Each row states its source, its confidence and its limits.

## Screenshots

Personal details are hidden in these copies: one email address and some local folder paths. The originals are kept privately.

| File | What it shows |
| --- | --- |
| [X0-6.png](screenshots/X0-6.png) | The sharing notice shown before a repository is added (O-042). Email address hidden |
| [X1-1.png](screenshots/X1-1.png) | X1: the step label reads "Found uses of create_user" although the search returned 0. The final answer lists the three correct callers (O-032, O-036). Local path hidden |
| [X1-2.png](screenshots/X1-2.png) | The same kind of step, expanded: the raw reply shows `"count": 0`, `"truncated": false` and its source, with no warning (O-075) |
| [X6-5.png](screenshots/X6-5.png) | X6 run A: the plan summary and the approval panel with its 12 allowed commands (O-017, O-018, O-019). Local path hidden |
| [X4-1.png](screenshots/X4-1.png) | X4: the Files graph, "77 nodes · 111 edges · 41 unconnected hidden" (O-061, O-062). Local path hidden |
| [X4-7.png](screenshots/X4-7.png) | X4: the `crud.py` panel reads "0 in" and "nothing here imports it", although three application files import it (O-064) |
| [X4-13.png](screenshots/X4-13.png) | X4: the `routes/users.py` panel reads "0 in". The old rename plan is still offered for approval in Tasks (O-072, O-073). Local path hidden |
| [X4-11.png](screenshots/X4-11.png) | X4: the Modules view with the data layer on. The `user` and `item` tables are linked only to one migration (O-068) |

The documents cite other screenshots by file name, such as `X0-3.png`. Those are kept privately with the rest of the working evidence.

## Not published

These working materials support the evidence but stay private, because they contain personal set-up details, raw agent output or local paths:

- the experiment worksheet and the raw answer files for each run;
- the coding agent's session records and Code0's output logs;
- the agent's full rename plan text;
- original, unredacted screenshots;
- dated text copies of Frigga's web pages.

## Checking the numbers yourself

The correct answers (K1 to K8) and the import-link counts can be reproduced from the public repository with the scripts in [`tools/`](../tools/README.md).
