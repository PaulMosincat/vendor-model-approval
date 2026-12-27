# Merrowgate architecture

[Cybersecurity stack · Weeks 9–20](Security.md)

**Week 6 update** · [Live scoring evidence](https://github.com/PaulMosincat/vendor-model-approval/blob/development/notes/Development/Week-06/Paul/README.md) · [Weeks 6–12 checks](https://github.com/PaulMosincat/vendor-model-approval/blob/development/notes/Development/Capabilities.md)

Flask now calls the scorecards and comparison module. The JSON records provide setup fields. The diagrams below document the Week 5 starting point and the target workflow. Reports and storage remain future work.

[Project overview](../../README.md) · [Database options](Database.md) · [Development tools](#development-tools) · [Week 5 evidence](https://github.com/PaulMosincat/vendor-model-approval/blob/development/notes/Development/Week-05/README.md)

**Week 5 baseline.** The reviewer can use a local Flask screen. Two scorecards can also score synthetic transactions. The screen still displays fixed examples. No database, external vendor or AI agent is involved in a review.

## Week 5 baseline

```mermaid
flowchart LR
  subgraph Preview["Paul · review preview"]
    U["Browser"] -->|Select and run| F["Flask"]
    J["12 fixed JSON examples"] --> F
    F -->|Rendered HTML| U
  end
  subgraph Scoring["Mustafa · separate scoring tests"]
    C["124 synthetic transactions"] --> B["fraud-v1"]
    C --> N["fraud-v2"]
    B --> T["Repeatability tests"]
    N --> T
  end
```

| Component on development | Responsibility |
| --- | --- |
| [Flask routes](https://github.com/PaulMosincat/vendor-model-approval/blob/development/app.py) | GET / returns setup fields. POST /preview/&lt;slug&gt; looks up an example, checks version consistency and renders a result with a new run ID. |
| [Browser controls](https://github.com/PaulMosincat/vendor-model-approval/blob/development/static/desk.js) | Clear the previous response on change, ignore late responses and move focus to the recommendation. |
| [Scorecards](https://github.com/PaulMosincat/vendor-model-approval/blob/development/notes/Development/Week-05/Mustafa/classifiers.py) | Score each synthetic transaction. The 50-point flag threshold is separate from the bank’s limit on missed cases. |

## Target workflow

```mermaid
flowchart TD
  A["Reviewer selects a batch and update"] --> B["Flask loads bank policy and model outputs"]
  B --> C{"Requested and reported versions match?"}
  C -->|No or missing| D["Block · skip evaluation"]
  C -->|Yes| E{"Complete labels, matching unique IDs and bank limit?"}
  E -->|No| F["Review · skip evaluation"]
  E -->|Yes| G["Count misses and false alarms for each model"]
  G --> H{"Update above miss limit?"}
  H -->|Yes| I["Block · show comparison"]
  H -->|No| J{"Either count increased?"}
  J -->|Yes| K["Review · show comparison"]
  J -->|No| L["Approve · show comparison"]
  D --> R["One decision record"]
  F --> R
  I --> R
  K --> R
  L --> R
  R --> V["Reviewer screen and future report"]
  R -. Optional history .-> S["Proposed SQLite store"]
```

**Week 6 integration test.** Request fraud-v2 and return fraud-v1. The evaluator must receive zero calls. The response must omit aggregate counts. Then use matching versions on the card batch. A change from one to four misses against a limit of two must block with the comparison visible.

**Weeks 7–9.** Render the calculated decision, test the complete local workflow, then reuse the same record for reports. Add persistence only if a reviewer must reopen a run after restart. A recommendation never initiates deployment.

### What crosses the browser boundary

- The server owns labels, raw rows, predictions, scores and the bank policy. The browser can display the bank limit but cannot set it.
- Send the [agreed fields](https://github.com/PaulMosincat/vendor-model-approval/blob/development/notes/Development/Week-04/README.md) only. Missing evidence means Not evaluated. Omit the counts key entirely. A measured zero is different.
- Keep **Simulated verification** visible. Comparing names cannot establish model identity. Real encrypted inference and proof verification remain a separate feasibility study.

## Development tools

The application runs independently of these tools. A Git checkout supplies the tracked instructions. Personal plugin installations, accounts and MCP server connections stay on each contributor’s machine.

| Tool | Role | Where it lives |
| --- | --- | --- |
| OpenSpec | Plan changes, define acceptance checks and validate the proposal | [Change documents](../../openspec/changes/) and seven skills in both shared skill folders |
| Approval demo review | Check version failures, withheld metrics and decision behavior | [Project review skill](../../.agents/skills/approval-demo-review/SKILL.md) |
| Impeccable and Caveman | Review UI quality and keep handoffs concise | [Shared agent skills](../../.agents/skills/) and [Claude Code skills](../../.claude/skills/) |
| Graphify | Trace relationships across code and notes. Refresh stale snapshots before relying on them. | [Codex instructions](../../.codex/skills/graphify/SKILL.md), local CLI and optional MCP server |
| Codebase Memory MCP and Understand Anything | Look up code paths or build an architecture map when a change spans multiple modules | Optional local servers and plugins |
| Ponytail, Skill Catalog and Research to Product | Scope small changes, find skills and turn evidence into product questions | Personal skill bundles |
| Codex, Claude and Antigravity Swarm | Implement changes, critique design and independently review selected cases | External development clients. Use synthetic material only. |
| Obsidian and GitHub | Read the notes locally and share reviewed changes | [Vault home](../Home.md) and versioned Markdown |

Use one focused review for routine changes. Reserve parallel reviews for separate questions, such as version handling and keyboard behavior. Keep credentials, local indexes and database files out of Git.

## Engineering workflow on development

Use the [project review skill](https://github.com/PaulMosincat/vendor-model-approval/blob/development/.agents/skills/engineering-review/SKILL.md) to choose one guide per task. Use pstack for impact analysis, Matt Pocock's TDD for one behavior at a time and gstack for diff review. The [Obsidian wiki](https://github.com/PaulMosincat/vendor-model-approval/blob/development/notes/Wiki/Index.md) keeps answers linked to evidence. Flask runs independently of these tools.
