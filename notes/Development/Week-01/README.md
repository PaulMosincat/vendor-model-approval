# Week 1 · Should the bank approve the fraud model update?

[Paul’s proposal](Paul/Proposal.md) · [Mustafa’s six transactions](Mustafa/Fraud%20rules.md) · [Evidence and pilot plan](Paul/Evidence.md) · [All weeks](../README.md)

## The problem

A bank’s fraud team is deciding whether to replace its current model with a vendor’s update. A report that says “passed” leaves two questions unanswered. **Did the vendor report the version the bank requested? Did the update catch enough fraud on the bank’s test cases?**

These questions lead to different actions. If the bank requests version 2 and the response names version 1, the reviewer needs a corrected run. If version 2 matches but misses four cases against a limit of two, repeating the same run will not address the performance gap.

### Why this problem is worth investigating

[U.S. interagency guidance on model risk, sections VI–VII](https://www.federalreserve.gov/supervisionreg/srletters/sr2602a1.pdf) explains why proprietary vendor models can be difficult to validate. A bank may lack access to the vendor’s code, data or methodology. The guidance also describes the value of documenting recommendations and exceptions. It supports the need for careful review. It does not prescribe our thresholds or establish demand for a new product.

## Proposed solution

Build a local web app for a bank risk reviewer. The reviewer chooses a fixed synthetic batch, the requested version and a maximum number of missed fraud cases. The app would produce one decision record that a second reviewer could understand without reconstructing the run.

1. **Check the reported version.** Label the check **Simulated verification**. Stop on a mismatch and withhold scores. A matching name cannot prove which model ran.
2. **Check the evidence.** Require predictions for the same labeled cases from both models. Treat missing information as a reason for review.
3. **Compare outcomes.** Show both missed-fraud counts, the permitted maximum and the reason for the recommendation. The bank retains the release decision.
4. **Export the record.** Include the batch reference, versions, checks, decision and reason. Omit individual transactions and scores.

[Decision tree](Paul/Proposal.md#decision-tree) · [Nine proposed test scenarios](Paul/Proposal.md#wireframe-tests)

### What value would this add?

Tools such as [MLflow Model Registry](https://www.mlflow.org/docs/latest/model-registry/) already track model versions and lineage. Our narrower question is whether combining the reported version, the bank’s rule and the reason for a decision helps a reviewer choose the correct next action faster. The [pilot plan](Paul/Evidence.md#pilot-plan) compares the proposed report with separate records and measures accuracy, time and requests for clarification.

## Week 1 findings

**The worked examples show that a version match alone cannot justify approval.** They also expose a weakness in using missed fraud as the only performance rule. We checked the arithmetic with synthetic predictions. We have not measured a deployed model, customer demand or financial benefit.

## How the bank would decide

Follow these checks in order. A **miss** means the model cleared a transaction the bank labeled as fraud. The proposed policy gives the bank’s risk team responsibility for setting a limit before each batch.

| First applicable condition | Recommendation | Next action |
| --- | --- | --- |
| Expected or reported version missing, or versions differ | **Block** | Withhold scores and skip evaluation. Request the correct version. |
| Versions match but labels, predictions, baseline or limit are missing, or case IDs differ | **Review** | Obtain comparable evidence. A skipped count is unknown. |
| Evidence complete and update exceeds the limit | **Block** | Show the excess misses and request an improved update. |
| Evidence complete and update meets or beats the limit | **Approve under the draft rule** | Record the comparison and flag any remaining concerns for the reviewer. |

## What the synthetic cases show

Each batch has its own illustrative limit. Compare the models **within a row**. The batches differ in size and composition.

| Batch | Current misses | Update misses | Limit | Result |
| --- | ---: | ---: | ---: | --- |
| [M01](Mustafa/Fraud%20rules.md) · 3 fraud cases among 6 transactions | 2 | 1 | 1 | **Approve** at the limit |
| [T03](Paul/Proposal.md#wireframe-tests) · 20 fraud cases among 100 transactions | 1 | 4 | 2 | **Block** by 2 misses |

**What the totals hide.** On M01, both models raise one false alarm. The update clears a rent payment but flags a birthday gift. A model that flags all six transactions would also pass the missed-fraud rule, while disrupting all three legitimate purchases. This is the strongest reason to discuss a second safeguard.

**What the baseline tells us.** On T03, the update catches 16 of 20 fraud cases, down from 19. That is a drop from 95% to 80% recall. The update misses **three more than the baseline** and **two more than the limit**. The latter determines the block.

[Earlier three-case exercise](Mustafa/Three%20cases.md) · This separate example uses a zero limit to teach counting. Its limit applies only to that example.

## Research boundaries

- **Why the examples have limits.** [Dal Pozzolo et al., IEEE](https://doi.org/10.1109/TNNLS.2017.2736643) describe rare fraud events, delayed labels and changing behavior. These small batches illustrate decisions and cannot predict financial returns.
- **What remains research.** [Verifiable CryptoNets](https://arxiv.org/abs/2612.12546) explores proofs for encrypted inference. The proposed demo offers neither encryption nor proof verification.

### Reproduce the calculations

From the repository root, run `python notes/Development/Week-01/Paul/check_proposal.py`.

The [reference checks](Paul/check_proposal.py) read Mustafa’s M01 table and use constructed inputs for the other cases. [Evidence and test coverage](Paul/Evidence.md) explains what was checked. T09, which checks for stale scores after a blocked run, requires a working interface.

## Joint review before Week 2

- [ ] **Paul** — Confirm with Mustafa whether worsening from one miss to two should trigger Review when the limit is two. The draft currently approves.
- [ ] **Mustafa** — Confirm the batch limits and propose how to handle false alarms. Record any change to the worked examples.
- [ ] **Both** — Record the agreed rules and all three recommendations in one [shared issue](https://github.com/PaulMosincat/vendor-model-approval/issues). Link it here and update the [handoff](../../Handoff.md).

[Paul’s folder](Paul/README.md) · [Mustafa’s folder](Mustafa/README.md) · [Week 2 · Prepare test cases](../Week-02/README.md)
