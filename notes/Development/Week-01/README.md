# Week 1 · How should a bank evaluate a vendor’s fraud model update?

[Paul’s proposal](Paul/Proposal.md) · [Mustafa’s six cases](Mustafa/Fraud%20rules.md) · [Evidence](Paul/Evidence.md) · [Joint review #5](https://github.com/PaulMosincat/vendor-model-approval/issues/5)

**Finding.** The requested version can pass the version check and still miss too many fraud cases. The opposite risk matters too. A model that flags every transaction catches all fraud but also flags every legitimate purchase. A reviewer needs to see what passed, what failed and why.

**Week 1 complete.** Paul confirmed both partners agreed on the demo rules. [Issue #5](https://github.com/PaulMosincat/vendor-model-approval/issues/5) All examples use synthetic predictions.

## The problem

A bank must decide whether to replace its current fraud model with a vendor’s update. A single “passed” result leaves the reviewer guessing. Did the response identify the requested model? Did the update meet the bank’s performance rule? If anything failed, should the reviewer ask for another run, more evidence or a better model?

The distinction matters when the bank cannot inspect the vendor’s underlying code or training data. [U.S. interagency model risk guidance, sections VI–VII](https://www.federalreserve.gov/supervisionreg/srletters/sr2602a1.pdf) discusses these validation challenges and the value of documenting recommendations. The example thresholds below are our own.

## Proposed solution

A local web app would compare two model versions on the same synthetic cases. It would give the bank’s reviewer a recommendation, a reason and a next action. The bank retains the release decision.

The report would identify the batch, expected and reported versions, verification method, applicable limit, evaluation outcome and recommendation. It would omit raw transactions, labels and individual scores. If a check stops the run, the report would say **Not evaluated** instead of recording zero misses.

### Paul · Separate verification from approval

[Decision tree](Paul/Proposal.md#decision-tree) · [Eleven scenario designs](Paul/Proposal.md#wireframe-tests)

The first check compares version names. It must be labeled **Simulated verification**. Matching names cannot prove which model executed. Apply these rules in order and stop at the first matching row.

| Condition | Decision | Reviewer action |
| --- | --- | --- |
| Either version is absent or the names differ | **Block** | Withhold scores. Request the correct version. |
| Versions match but evidence is incomplete | **Review** | Obtain missing labels, predictions, baseline or limit. Reconcile case IDs. |
| Complete evidence and the update exceeds the limit | **Block** | Explain the excess misses and request an improved update. |
| Within limit but misses or false alarms increase | **Review** | Identify which count rose and request a manual decision. |
| Within limit and neither count increases | **Approve** | Record both comparisons. |

For example, T02 and T03 both block. T02 returns the wrong version, so the reviewer learns nothing about performance. T03 returns the expected version and fails a measurable requirement.

### Mustafa · Define the bank’s rule

[Worked transactions and counting diagram](Mustafa/Fraud%20rules.md) · [Earlier counting exercise](Mustafa/Three%20cases.md)

The bank assigns each synthetic case a known label before testing. **1 means fraud** and **0 means legitimate**. These labels stay separate from the model inputs. The bank’s risk team sets a maximum number of misses for each batch before the run. The vendor cannot change it.

- A **miss** occurs when a model clears a fraud case. Add one to that model’s count.
- A **false alarm** occurs when a model flags a legitimate transaction. Track it separately.
- An **absent prediction** makes the evidence incomplete. Never treat it as a cleared transaction.

Count separately for the current and proposed models on identical case IDs. Block above the missed-fraud limit. Otherwise require manual Review if either misses or false alarms increase relative to the baseline. Approve only when neither increases.

## What the examples show

Each row uses its own batch and limit. Compare the two models within a row.

| Example | Current misses | Update misses | Limit | Result |
| --- | ---: | ---: | ---: | --- |
| M01 · Six transactions | 2 | 1 | 1 | Approve |
| T03 · 100 transactions | 1 | 4 | 2 | Block |
| Earlier three-case exercise | 0 | 1 | 0 | Block |

**M01 · A customer trade-off.** Two purchases cost $48 each. One used stolen card details and the other was a legitimate birthday gift. The update flags both. It catches the stolen-card purchase and still misses the stolen-wallet fare. The total number of false alarms stays at one, but the affected customer changes from the rent payer to the gift buyer.

**T03 · A performance regression.** Of 20 fraud cases, the current model catches 19 and the update catches 16. Recall falls from 95% to 80%, a drop of 15 percentage points. The update misses three more cases than the baseline and two more than the bank permits. The second comparison triggers the block.

## What the evidence supports

Run the checks from the repository root.

```powershell
python notes/Development/Week-01/Paul/check_proposal.py
```

The [reference checks](Paul/check_proposal.py) read M01 directly and use constructed predictions for other scenarios. They check arithmetic and rule ordering. The browser, report and T09 stale-score check remain untested. See the [test record](Paul/Evidence.md).

- **Fraud research.** [Dal Pozzolo and colleagues](https://doi.org/10.1109/TNNLS.2017.2736643) describe rare fraud events, changing behavior and delayed labels. These small examples cannot establish deployment performance or savings.
- **Verification research.** [Verifiable CryptoNets](https://arxiv.org/abs/2612.12546) studies proofs for encrypted inference. The planned demo provides neither encrypted inference nor proof verification.
- **Business hypothesis.** [MLflow Model Registry](https://www.mlflow.org/docs/latest/model-registry/) already tracks versions and lineage. Our [pilot plan](Paul/Evidence.md#pilot-plan) tests whether one decision report helps reviewers choose the correct next action more quickly than separate records. Customer demand remains untested.

## Agreed safeguards

| Case | Comparison | Decision |
| --- | --- | --- |
| T05 | Misses stay at 2 against a limit of 2. False alarms are unchanged. | Approve |
| T10 | Misses rise from 1 to 2 against a limit of 2. | Manual Review |
| T11 | Flagging all M01 cases reduces misses to zero but raises false alarms from 1 to 3. | Manual Review |
| Priority check | Misses exceed the maximum and false alarms also rise. | Block |

Week 2 will turn the agreed examples into fixed test batches. [Handoff](../../Handoff.md)

[Paul’s work](Paul/README.md) · [Mustafa’s work](Mustafa/README.md) · [Handoff](../../Handoff.md) · [Week 2](../Week-02/README.md) · [All weeks](../README.md)
