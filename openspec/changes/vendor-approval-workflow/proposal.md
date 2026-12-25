# Week 1 · Should the bank approve this fraud model update?

**Week 1 rules approved** · [Decision tree](#decision-tree) · [Wireframe test cases](#wireframe-tests) · [Week 1 checklist](#week-one)

## Why

### 1. Executive summary

A risk reviewer opens a local web app to compare a proposed fraud model with the bank's current model. The screen answers two questions separately. **Does the reported version match the request?** **Does the update meet the bank's rule?** The reviewer can export an **Approve**, **Block** or **Review** recommendation with its reason.

### 2. Problem statement

Suppose a vendor sends version 2 for approval. The bank asks for a test on 100 synthetic transactions. A report saying “version 2 passed” leaves two risks unresolved.

- The response might identify a different version. Its scores would be irrelevant to this release decision.
- The version might match but miss four fraud cases where the current model missed one. A single green check would conceal that regression.

The reviewer needs to distinguish a request for a corrected run from a request for a better model.

### 3. Target users and stakeholders

| Person | Question | Evidence they need |
| --- | --- | --- |
| Bank risk reviewer | Can I recommend this update? | Expected and reported versions, comparison, decision and reason |
| Model owner | What needs fixing? | Which check stopped the run and what to supply next |
| Independent reviewer | Can I explain this recommendation later? | Batch reference, policy limit, outcome and reason in the report |

### 4. Research foundation

[Verifiable CryptoNets](https://arxiv.org/html/2612.12546v1#S7) motivates checking the computation before trusting its results. Our first demo uses **Simulated verification**. It compares version strings. A matching string cannot establish which model actually ran.

A later feasibility study would measure encrypted inference and proof verification on synthetic transaction data. The paper's image benchmarks cannot predict the latency of this workflow.

## What Changes

### 5. Proposed solution

Build a local Python and Flask application with HTML and CSS. The reviewer selects a repeatable scenario, checks the requested version and bank rule, then runs the comparison. Both classifiers use the same synthetic cases. The screen and export draw from the same decision record.

### 6. Core features

- **Stop a wrong-version result.** Identify the mismatch and request a rerun. Withhold scores and skip evaluation.
- **Explain a performance block.** Show the current model, update and allowed maximum side by side. Keep the passing version check visible.
- **Export the reasoning.** Provide enough information to explain the recommendation without including individual transactions or scores.

### 7. System architecture

```mermaid
flowchart LR
    UI[Reviewer in browser] -->|Select scenario| F[Local Flask app]
    F --> M[Two local classifiers]
    M --> V[Simulated version check]
    F -->|Expected version| V
    V -->|Mismatch| D[Decision record]
    V -->|Match| E[Check evidence and apply rule]
    P[Bank labels and limit] --> E
    E --> D
    D --> S[Result screen]
    D --> X[Exported report]
```

The classifier receives synthetic input features. The evaluator uses the expected labels and limit. These are logical responsibilities within the local demo. There is no external vendor connection.

### 8. End-to-end workflow

Sketch four views. They can share a page. Use the same view IDs in the wireframe and test notes.

| View | Reviewer action | Required content | Next action |
| --- | --- | --- | --- |
| W1 · Set up | Select a scenario | Batch ID, current model, expected version, configured limit and synthetic-data label | Run comparison |
| W2 · Verify | Inspect the response | Expected and reported versions, **Simulated verification**, pass or fail in words | On failure go straight to a blocked decision |
| W3 · Decide | Read the recommendation | Decision, plain-language reason and next step. Show counts only for a complete comparison. | Export or choose another scenario |
| W4 · Report | Check the record | Batch ID, versions, verification type and outcome, limit, evaluation result, decision and reason | Return to W1 |

<a id="decision-tree"></a>
### 9. Verification and approval logic

```mermaid
flowchart TD
    A[Run selected scenario] --> B{Both versions present and equal?}
    B -->|No| C[Block - withhold scores and request rerun]
    B -->|Yes| D{Complete evidence on identical cases?}
    D -->|No| E[Review - identify missing evidence]
    D -->|Yes| F{Candidate misses above limit?}
    F -->|Yes| G[Block - explain excess misses]
    F -->|No| K{More misses or false alarms than baseline?}
    K -->|Yes| L[Manual Review - identify the increase]
    L --> I
    K -->|No| H[Approve]
    C --> I[Record decision and reason]
    E --> I
    G --> I
    H --> I
    I --> J[Offer report export]
```

**Order matters.** A version mismatch takes priority even if the baseline is missing. After a match, require a baseline, candidate predictions, labels for the same case IDs and a configured limit. Missing evidence cannot count as zero misses.

**Agreed policy** · Block above the missed-fraud limit. Otherwise require manual Review if either misses or false alarms increase relative to the baseline. Approve only when neither increases. [Issue #5](https://github.com/PaulMosincat/vendor-model-approval/issues/5)

<a id="wireframe-tests"></a>
### 10. Demonstration scenarios and wireframe tests

**Worked example · T03** — Batch `SYN-100` contains 100 synthetic transactions, including 20 labeled fraud. The bank requests `fraud-v2` and receives `fraud-v2`. For illustration, count a miss when a fraud case is classified as legitimate. The example limit is two misses. These numbers are proposed fixtures, not measured results or an agreed bank policy.

| Measure | Current · fraud-v1 | Update · fraud-v2 |
| --- | ---: | ---: |
| Fraud cases detected | 19 of 20 | 16 of 20 |
| Misses | 20 − 19 = 1 | 20 − 16 = 4 |
| Fraud recall | 95% | 80% |

**Suggested W3 copy**

> **Simulated verification passed** · Expected fraud-v2, received fraud-v2.
>
> **Block update** · The update missed 4 fraud cases. The limit is 2. The current model missed 1 on the same batch.
>
> Ask the vendor to improve the model and rerun the comparison.

**Wireframe test matrix** — Start each scenario at W1. Unless overridden, use unchanged false-alarm counts, matching versions, complete evidence and a limit of two. Counts below are current → proposed. Each row is a separate test setup. Keep the same inputs and predictions for both models within each comparison.

| ID | Setup | W2 | W3 and W4 expected result |
| --- | --- | --- | --- |
| T01 | Passing control, 1 → 0 | Pass | **Approve** · 0 misses within limit |
| T02 | Request v2, receive v1 | Fail | **Block** · wrong version, no metrics, evaluation skipped |
| T03 | Worked regression, 1 → 4 | Pass | **Block** · 2 over limit, show both counts |
| T04 | No baseline | Pass | **Review** · request the baseline for this batch |
| T05 | Boundary, 2 → 2 | Pass | **Approve** · exactly at the inclusive limit |
| T06 | Reported version absent and baseline missing | Fail | **Block** · version missing, skip comparison |
| T07 | Equal batch sizes, one case ID differs | Pass | **Review** · request matching cases |
| T08 | Label or limit absent, test each separately | Pass | **Review** · name the missing input |
| T09 | Run T03, then switch to T02 | Pass then fail | **Block** · prior counts disappear from screen and new export |
| T10 | Misses 1 → 2 at limit 2 | Pass | **Review** · more misses |
| T11 | M01 flag-all variant, misses 2 → 0 at limit 1, false alarms 1 → 3 | Pass | **Review** · more false alarms |

For T01 and T05 use separate named test batches from T03 so identical model inputs never require different predictions. For each run, copy the [test template](../../../notes/Testing/Test%20run%20template.md) and record the ID, wireframe link, expected result, observed result and owner. Leave unrun checks marked pending.

### How does the bank count missed fraud?

A miss occurs when the bank labels a synthetic transaction as fraud (`1`) and the model calls it legitimate (`0`). The bank’s risk team sets the maximum before the test. The update meets the limit if it misses that many cases or fewer.

> **T03 · Simulated verification passed. Update blocked.**
>
> The update caught 16 of 20 fraud cases, leaving **4 misses**. The bank allowed **2**. The current model missed **1** on the same batch.

[See how to count a miss and check the limit →](fraud-rules.md)

The [earlier three-case example](../../../notes/Development/Week-01/Mustafa/Three%20cases.md) tests counting by hand. SYN-100 tests the screen layout with larger counts. Each batch has its own illustrative limit. Neither sets the final policy.

### 11. Security and privacy requirements

| Risk | Control | How to check |
| --- | --- | --- |
| Untrusted results reach the reviewer | Stop on the server before evaluation. Return only safe decision fields. | For T02 and T06 inspect the response body, rendered page and export. Confirm the evaluator was never called. |
| A stale result appears valid | Clear previous results when the scenario changes. Bind each export to the displayed run. | Replay T09 and check the batch and version fields. |
| A report exposes transaction data | Use synthetic inputs only. Exclude rows, per-case scores and labels from the export. | Inspect every report, including blocked cases. |

### 12. Accessibility requirements

Target [WCAG 2.2 AA](../../../README.md#accessibility-acceptance-checks). Annotate the wireframe with the tab order, visible focus and announcement text. Later, test the implemented screens with a keyboard and screen reader.

- Reach the scenario selector, run action, decision and export without a mouse. Keep focus visible and unobscured.
- Announce both outcomes together, for example “Version check passed. Update blocked. Four misses exceed the limit of two.” Never rely on green or red alone.
- Check normal text at 4.5:1 contrast and large text at 3:1. Test 200% text resize and reflow at 320 CSS pixels. Record any lost content or controls.

### 13. Acceptance criteria

| Milestone | Evidence required |
| --- | --- |
| Wireframe review | A teammate can follow T01–T11, identify the decision and explain the next action without coaching. Mark each missing screen state. |
| Functional demo | Automated checks reproduce each agreed outcome, including equality at the limit. A mismatch returns no scores and invokes no approval evaluation. |
| Report review | Screen and export agree for every run. A skipped comparison reads “Not evaluated” and never displays a fabricated zero. |
| Accessibility review | Record keyboard, screen reader, contrast and reflow results with a reproduction step and owner for each failure. |

### 14. Technical limitations

The demo recommends a decision. It cannot deploy a model or prove execution. Equal false-alarm totals can still affect different customers, as M01 shows.

## Capabilities

### New Capabilities

- `approval-workflow` — [Acceptance scenarios](specs/approval-workflow/spec.md) for version checks, evaluation, safe reporting and accessible review.

### Modified Capabilities

None.

## Impact

### 15. Team responsibilities

| Owner | Bring to the Week 1 review | Use it for next |
| --- | --- | --- |
| Paul | Decision tree, W1–W4 content and the fields withheld after failure | Sketch the three presentation cases and incomplete-evidence state |
| Mustafa | Proposed fraud label, counting example, limit owner and proposed limit | Prepare reproducible synthetic batches and expected predictions |
| Both | Agreed on both Review triggers in [Issue #5](https://github.com/PaulMosincat/vendor-model-approval/issues/5) | Prepare fixed test batches |

<a id="week-one"></a>
### 16. Week 1 deliverables

- [x] Linked the combined proposal and fraud rules in [Issue #5](https://github.com/PaulMosincat/vendor-model-approval/issues/5).
- [x] Confirmed the bank sets the limit and both increases require Review within it.
- [x] Documented the four decision paths and checked their reference outcomes.
- [x] Recorded joint approval in [Issue #5](https://github.com/PaulMosincat/vendor-model-approval/issues/5). Week 2 will use these rules.

[Roadmap](../../../README.md#four-month-roadmap) · [Design](design.md) · [Task list](tasks.md)

## Week 4 · Approved UI and scoring handoff

[Paul’s field definitions and acceptance checks](../../../notes/Development/Week-04/Paul/README.md) · [Example responses](../../../notes/Development/Week-04/Paul/examples.json)

Paul and Mustafa approved the [field contract and decision order](../../../notes/Development/Week-04/README.md) and [scoring checks](../../../notes/Development/Week-04/Mustafa/test_handoff.py). One record serves the UI, print and JSON. Missing or mismatched versions block before evaluation. Incomplete evidence after a match requires Review. Omit aggregate_counts in both paths. Week 5 can start.
