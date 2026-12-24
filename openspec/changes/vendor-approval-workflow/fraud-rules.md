# Week 1 · How does the bank count missed fraud?

**Mustafa Hasan** · Proposed for review with Paul · [Decision tree](https://github.com/PaulMosincat/vendor-model-approval/blob/4491edb/openspec/changes/vendor-approval-workflow/proposal.md#decision-tree) · [Wireframe tests](https://github.com/PaulMosincat/vendor-model-approval/blob/4491edb/openspec/changes/vendor-approval-workflow/proposal.md#wireframe-tests)

> **T03 · Version check passed. Update blocked.**
>
> The bank asked for `fraud-v2` and the vendor reported `fraud-v2`. The update missed **4** fraud cases. The bank allowed **2**. The current model missed **1** on the same transactions.

## What counts as a miss?

Before the test, the bank gives each synthetic transaction a label. **1 means fraud** and **0 means legitimate**. The models see the transaction details. The bank keeps the labels to check their predictions.

A **miss** happens when the bank labels a transaction as fraud and the model calls it legitimate. Each such transaction adds one to that model’s count.

```mermaid
flowchart TD
    A{"What is the bank's label?"}
    A -->|Fraud| B{Did the model flag it?}
    A -->|Legitimate| C{Did the model flag it?}
    B -->|Yes| D[Fraud caught]
    B -->|No| E["Missed fraud · Add 1"]
    C -->|Yes| F[False alarm]
    C -->|No| G[Correctly cleared]
    classDef miss fill:#FDE8E7,stroke:#A12B27,color:#651B18,stroke-width:2px
    class E miss
```

A false alarm can inconvenience a customer, but it adds **zero** to the missed-fraud count. The demo tracks missed fraud as its approval rule.

## Who sets the limit?

The bank’s risk team sets the maximum for the batch before testing. The vendor cannot change it. For this example, the proposed maximum is **2 misses**. Exactly 2 meets the limit. The third miss puts the update over it.

Count only after **Simulated verification** passes and both models have predictions for the same labeled transactions. A version mismatch means **Block** and no scores are shown. Missing evidence, such as a baseline or limit, means **Review** after a match. A skipped count is never zero.

## T03 · Where did the four misses come from?

Of the 100 synthetic transactions in `SYN-100`, the bank labeled 20 as fraud. Start with those 20 and subtract the number each model caught.

| On the same 20 fraud cases | Current · fraud-v1 | Update · fraud-v2 |
| --- | ---: | ---: |
| Fraud caught | 19 | 16 |
| Fraud missed | 20 − 19 = **1** | 20 − 16 = **4** |
| Share of fraud caught (recall) | 95% | 80% |

**Why block?** The update missed **3 more** cases than the current model and **2 more** than the bank allows. The second comparison determines the recommendation under the proposed rule.

These figures are a worked example for the wireframe. The team still needs to run the classifiers on synthetic test data.

## What happens at the limit?

Assume matching versions, complete evidence and a maximum of two misses.

| Scenario | Current misses | Update misses | Recommendation |
| --- | ---: | ---: | --- |
| T01 · Passing control | 1 | 0 | **Approve** · Below the limit |
| T05 · Exact boundary | 2 | 2 | **Approve** · Meets the limit |
| T03 · Regression | 1 | 4 | **Block** · Two over the limit |

**For joint review** · What if the current model misses **1** and the update misses **2**? The draft rule would approve the update because it meets the limit. Paul and Mustafa still need to decide whether the increase alone should trigger **Review**.
