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

For example, if the bank permits zero misses, one missed case blocks a matching update. Zero is illustrative. Mustafa will propose the label, counting rule and limit owner for joint review.

## Capabilities

### New Capabilities

- `approval-workflow`: Check the reported version, evaluate eligible results and export a decision with reasons.

### Modified Capabilities

None.

## Impact

Week 1 delivers a plan for review. Future work covers the local Flask interface, scoring rules, tests and report. No production data, automated deployment, encryption or cryptographic proofs are included.

Read the [design](design.md), [acceptance scenarios](specs/approval-workflow/spec.md) and [task list](tasks.md).
