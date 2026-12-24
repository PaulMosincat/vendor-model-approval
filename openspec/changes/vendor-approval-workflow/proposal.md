# Week 1 proposal · Should the bank accept the update?

## Why

A bank risk reviewer needs to know whether the vendor returned the requested version and whether that update catches enough fraud. A matching version can still miss too many cases. The reviewer needs to see why an update was blocked before recommending deployment.

## What Changes

Run the current and proposed classifiers on the same synthetic cases. Show **Simulated verification** separately from the recommendation. Matching version strings cannot prove which model ran.

| What the reviewer sees | Decision | Reason |
| --- | --- | --- |
| Version mismatch | Block | Hide scores and skip the performance check. |
| Version matches, baseline missing | Review | Obtain comparable evidence before deciding. |
| Version matches, complete evidence, misses within limit | Approve | The update meets the agreed rule. |
| Version matches, complete evidence, misses above limit | Block | Show the missed count and allowed limit. |

### Week 1 fraud rules proposed by Mustafa

**Synthetic fraud label.** The bank assigns each fictional transaction a known answer before testing. A label of `1` means fraud and `0` means legitimate. The bank keeps these answers separate from the inputs the models see.

**Missed fraud.** Count one miss each time a model predicts legitimate (`0`) for a transaction labeled fraud (`1`). Flagging a legitimate transaction is a false alarm and adds no misses. After verification passes and the evidence is complete, count misses separately for each model on the same transactions.

**Limit owner.** The bank's risk team sets the maximum number of misses for the fixed batch before the test. The vendor cannot change it. The candidate meets this limit when its count is equal to or below the maximum. A missing limit requires Review.

Assume the version matches and the bank allows zero misses for this example.

| Synthetic transaction | Bank label | Current model | Proposed update |
| --- | --- | --- | --- |
| A | 1 | 1 | 1 |
| B | 1 | 1 | 0 |
| C | 0 | 0 | 1 |

The current model misses zero. The update misses B and raises a false alarm on C, so it misses one fraud case. One exceeds zero, so the decision is **Block**. If the update also flagged B, it would meet the zero limit and receive **Approve**. Zero is an example for joint review.

## Capabilities

### New Capabilities

- `approval-workflow`: Check the reported version, evaluate eligible results and export a decision with reasons.

### Modified Capabilities

None.

## Impact

Week 1 delivers a plan for review. Future work covers the local Flask interface, scoring rules, tests and report. No production data, automated deployment, encryption or cryptographic proofs are included.

Read the [design](design.md), [acceptance scenarios](specs/approval-workflow/spec.md) and [task list](tasks.md).
