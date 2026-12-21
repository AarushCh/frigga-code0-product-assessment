# PRD: Coverage Receipt

[Product_Requirements_Document.md](Product_Requirements_Document.md) is the complete PRD (version 1.1) for Coverage Receipt, the feature chosen from the [three proposals](../feature-proposals/Coverage_Receipt.md).

## Sections

1 Document control · 2 Executive summary · 3 Background · 4 Problem statement · 5 Objectives · 6 Personas · 7 User stories · 8 Functional requirements (FR-001 to FR-016) · 9 Non-functional requirements · 10 User journey · 11 Workflow diagrams · 12 Wireframes (8 states) · 13 Technical considerations · 14 Implementation milestones · 15 Success metrics · 16 Acceptance criteria (AC-01 to AC-23) · 17 Risks and open questions · 18 Future scope

## Diagrams

The three diagrams are embedded in the PRD, and GitHub renders them there. The same Mermaid source is in [`diagrams/`](diagrams/):

| File | PRD section | Shows |
| --- | --- | --- |
| [search_guard.mmd](diagrams/search_guard.mmd) | 11.1 | Inside one search tool: the ordered status rules and the zero-result guard, for each repository |
| [receipt_workflow.mmd](diagrams/receipt_workflow.mmd) | 11.2 | One answer, from the developer's question through the tool calls to the receipt |
| [status_aggregation.mmd](diagrams/status_aggregation.mmd) | 11.3 | How the statuses of several calls combine into one receipt line |

To view a `.mmd` file outside GitHub, paste it into the [Mermaid Live Editor](https://mermaid.live).
