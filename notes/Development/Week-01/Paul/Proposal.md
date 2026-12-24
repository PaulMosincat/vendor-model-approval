# Week 1 · Should the bank approve this fraud model update?

**Draft for Paul and Mustafa** · [Decision tree](#decision-tree) · [Wireframe test cases](#wireframe-tests) · [Week 1 checklist](#week-one)

## The decision we want to test

**Should a bank accept an update that catches more fraud but flags a different customer's legitimate purchase?** In [Mustafa's six synthetic cases](../Mustafa/Fraud%20rules.md), both versions raise one false alarm. The update clears a valid rent payment but flags a birthday gift. It also catches a stolen-card purchase the current model misses.

| Example | What changed | Proposed recommendation | What the reviewer should do |
| --- | --- | --- | --- |
| M01 · six transactions | Misses fall from 2 to 1. Limit 1. | Approve under the example rule | Record that false alarms changed customers. |
| T03 · 100 transactions | Misses rise from 1 to 4. Limit 2. | Block despite matching versions | Ask the vendor to address the two excess misses. |
| T02 · wrong version | The response identifies a different update. | Block before counting | Request a corrected run. Never treat a skipped count as zero. |

**What we are asking for** — Invite a fraud operations lead and an independent model reviewer to walk through these cases using synthetic data. Ask whether they can explain the outcome and next action from the report alone. This is a proposal for a pilot exercise. No bank has endorsed these rules in this proposal.

**Evidence status** — The numbers are hand-authored examples. [Reproduce the checks](Evidence.md) to verify the arithmetic and the draft decision rules. The app, deployment safety, customer demand and financial benefit remain untested.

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

**Banking need.** U.S. interagency guidance discusses how proprietary vendor models can complicate validation and why model documentation matters. That supports a review process with recorded evidence. The agencies do not prescribe our example limits or endorse this product. See [SR 26-2, sections VI–VII](https://www.federalreserve.gov/supervisionreg/srletters/sr2602a1.pdf) and [applicability](https://www.federalreserve.gov/supervisionreg/srletters/sr2602.htm).

**Limits of our data.** Dal Pozzolo and colleagues describe changing fraud patterns, rare fraud events and delays in obtaining labels. Our 20 fraud cases in 100 are chosen to make the arithmetic visible. They cannot establish a real fraud rate or estimate losses prevented. [Peer-reviewed IEEE study](https://doi.org/10.1109/TNNLS.2017.2736643).

**Research direction.** The following work is an arXiv preprint.

[Verifiable CryptoNets](https://arxiv.org/html/2612.12546v1#S7) motivates checking the computation before trusting its results. Our first demo uses **Simulated verification**. It compares version strings. A matching string cannot establish which model actually ran.

A later feasibility study would measure encrypted inference and proof verification on synthetic transaction data. The paper's image benchmarks cannot predict the latency of this workflow.

## What Changes

### 5. Proposed solution

Build a local Python and Flask application with HTML and CSS. The reviewer selects a repeatable scenario, checks the requested version and bank rule, then runs the comparison. Both classifiers use the same synthetic cases. The screen and export draw from the same decision record.

#### Why would a team adopt this?

[MLflow Model Registry](https://www.mlflow.org/docs/latest/model-registry/) already tracks model versions, lineage and aliases. Our hypothesis is narrower. A reviewer handling an external update could spend less time reconstructing why a release was blocked if the version check, bank rule and next action appeared together.

Test that hypothesis against the team's usual process before claiming savings. [Pilot plan and evidence limits](Evidence.md#pilot-plan).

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
    F -->|No| H[Approve under proposed rule]
    C --> I[Record decision and reason]
    E --> I
    G --> I
    H --> I
    I --> J[Offer report export]
```

**Order matters.** A version mismatch takes priority even if the baseline is missing. After a match, require a baseline, candidate predictions, labels for the same case IDs and a configured limit. Missing evidence cannot count as zero misses.

**Policy question for Week 1.** The tree uses an inclusive maximum. If the current model misses one case and the update misses two against a limit of two, should the reviewer approve or investigate the regression? The current draft approves under the limit alone. Paul and Mustafa must settle this before locking the tests.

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

**Wireframe test matrix** — Start each scenario at W1. Unless overridden, use matching versions, complete evidence and a limit of two. Counts below are current → proposed. Each row is a separate test setup. Give both models the same input cases. Keep each model’s own predictions fixed when repeating a run. The two models may disagree.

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

For T01 and T05 use separate named test batches from T03 so identical model inputs never require different predictions. For each run, copy the [test template](../../../Testing/Test%20run%20template.md) and record the ID, wireframe link, expected result, observed result and owner. Leave unrun checks marked pending.

### 11. Security and privacy requirements

| Risk | Control | How to check |
| --- | --- | --- |
| Untrusted results reach the reviewer | Stop on the server before evaluation. Return only safe decision fields. | For T02 and T06 inspect the response body, rendered page and export. Confirm the evaluator was never called. |
| A stale result appears valid | Clear previous results when the scenario changes. Bind each export to the displayed run. | Replay T09 and check the batch and version fields. |
| A report exposes transaction data | Use synthetic inputs only. Exclude rows, per-case scores and labels from the export. | Inspect every report, including blocked cases. |

### 12. Accessibility requirements

Target [WCAG 2.2 AA](../../../../README.md#accessibility-acceptance-checks). Annotate the wireframe with the tab order, visible focus and announcement text. Later, test the implemented screens with a keyboard and screen reader.

- Reach the scenario selector, run action, decision and export without a mouse. Keep focus visible and unobscured.
- Announce both outcomes together, for example “Version check passed. Update blocked. Four misses exceed the limit of two.” Never rely on green or red alone.
- Check normal text at 4.5:1 contrast and large text at 3:1. Test 200% text resize and reflow at 320 CSS pixels. Record any lost content or controls.

### 13. Acceptance criteria

| Milestone | Evidence required |
| --- | --- |
| Wireframe review | A teammate can follow T01–T09, identify the decision and explain the next action without coaching. Mark each missing screen state. |
| Functional demo | Automated checks reproduce each agreed outcome, including equality at the limit. A mismatch returns no scores and invokes no approval evaluation. |
| Report review | Screen and export agree for every run. A skipped comparison reads “Not evaluated” and never displays a fabricated zero. |
| Accessibility review | Record keyboard, screen reader, contrast and reflow results with a reproduction step and owner for each failure. |

#### Two challenge questions for the presentation

| Challenge | Expected observation | What it exposes |
| --- | --- | --- |
| Flag every M01 transaction | Zero misses and three false alarms. The current rule would approve. | A false-alarm safeguard needs a separate policy decision before a real pilot. |
| Change from one miss to two with a limit of two | The draft approves. The proposed alternative sends it for review. | The bank must decide whether deterioration within the limit matters. |

### 14. Technical limitations

The demo recommends a decision. It cannot deploy a model, authenticate a vendor or prove execution. A missed-fraud rule alone does not measure false alarms or establish production readiness. A classifier that flags every transaction would miss no fraud while disrupting legitimate customers. Flag that limitation during the presentation.

## Capabilities

### New Capabilities

- `approval-workflow` — [Acceptance scenarios](../../../../openspec/changes/vendor-approval-workflow/specs/approval-workflow/spec.md) for version checks, evaluation, safe reporting and accessible review.

### Modified Capabilities

None.

## Impact

### 15. Team responsibilities

| Owner | Bring to the Week 1 review | Use it for next |
| --- | --- | --- |
| Paul | Decision tree, W1–W4 content and the fields withheld after failure | Sketch the three presentation cases and incomplete-evidence state |
| Mustafa | Proposed fraud label, counting example, limit owner and proposed limit | Prepare reproducible synthetic batches and expected predictions |
| Both | Resolve the within-limit regression question and check the examples by hand | Agree on expected results before turning the matrix into automated tests |

<a id="week-one"></a>
### 16. Week 1 deliverables

- [ ] Link this proposal and Mustafa's definitions in one shared GitHub issue.
- [ ] Confirm the rule owner, exact boundary and handling of a worse result within the limit.
- [ ] Walk through T01–T04 together. Explain why T02 and T03 both block but require different follow-up.
- [ ] Record agreement and any remaining changes in the issue. Carry the agreed examples into Week 2 test data and Week 3 wireframes.

[Roadmap](../../../../README.md#four-month-roadmap) · [Design](../../../../openspec/changes/vendor-approval-workflow/design.md) · [Task list](../../../../openspec/changes/vendor-approval-workflow/tasks.md)
