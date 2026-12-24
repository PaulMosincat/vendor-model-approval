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

### How does the bank count missed fraud?

A miss occurs when the bank labels a synthetic transaction as fraud (`1`) and the model calls it legitimate (`0`). The bank’s risk team sets the maximum before the test. The update meets the limit if it misses that many cases or fewer.

> **T03 · Simulated verification passed. Update blocked.**
>
> The update caught 16 of 20 fraud cases, leaving **4 misses**. The bank allowed **2**. The current model missed **1** on the same batch.

[See how to count a miss and check the limit →](fraud-rules.md)

## Capabilities

### New Capabilities

- `approval-workflow`: Check the reported version, evaluate eligible results and export a decision with reasons.

### Modified Capabilities

None.

## Impact

Week 1 delivers a plan for review. Future work covers the local Flask interface, scoring rules, tests and report. No production data, automated deployment, encryption or cryptographic proofs are included.

Read the [design](design.md), [acceptance scenarios](specs/approval-workflow/spec.md) and [task list](tasks.md).
