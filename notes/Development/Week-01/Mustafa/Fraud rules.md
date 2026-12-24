# Week 1 · Which fraud cases did the update miss?

**Mustafa Hasan** · [Week 1](README.md) · [Paul’s decision tree](../Paul/Proposal.md#decision-tree)

> **Two $48 purchases. Only one was fraud.**
>
> A thief used stolen card details to buy a gift card. The cardholder bought another gift card for a birthday. The update flagged both. It caught one fraud case and raised one false alarm.

## Six transactions, three pairs

The bank’s risk team sets the maximum before testing. For this fictional batch, **M01**, the bank allows **one missed fraud case**. The vendor cannot change that limit.

Assume **Simulated verification** passes. The bank requested `fraud-v2` and the response reports `fraud-v2`. Both models have a prediction for every case below. These are hand-written examples for discussion, not measured model results.

| ID | What happened | Bank label | Current · v1 | Update · v2 |
| --- | --- | --- | --- | --- |
| A1 | A thief bought a $48 gift card with stolen card details. | 1 | Clear | Flag |
| A2 | The cardholder bought a $48 birthday gift card. | 0 | Clear | Flag |
| B1 | Someone took over an account and sent $620 to a new recipient. | 1 | Flag | Flag |
| B2 | The account holder sent a $620 rent payment to a new landlord. | 0 | Flag | Clear |
| C1 | Someone used a stolen wallet to pay a $12 transit fare. | 1 | Clear | Clear |
| C2 | The cardholder paid a $12 fare on the usual commute. | 0 | Clear | Clear |

**Reading the table** · Flag means the model predicts fraud. Clear means it predicts a legitimate transaction. The stories explain the bank’s labels to the reviewer. They are kept out of the model inputs.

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

## Did the update meet the limit?

Start with the three rows labeled fraud. Cross out every case the model flagged. The remaining IDs are its misses.

| Measure | Current · v1 | Update · v2 |
| --- | --- | --- |
| Fraud caught | B1 | A1, B1 |
| Fraud missed | A1, C1 · **2** | C1 · **1** |
| False alarms | B2 · **1** | A2 · **1** |

> **Approve under the agreed rule** · The update missed one case, exactly the maximum allowed. It caught the unauthorized gift card purchase that the current model missed. Both models still missed the stolen-wallet fare.

**What the totals hide** · Each model raised one false alarm, but different people would have been affected. The update cleared the rent payment and flagged the birthday gift. The rule compares counts. More false alarms or more misses require manual Review when the update stays within the missed-fraud limit.

## When should the reviewer stop?

- **Block** if the reported version is missing or different. Withhold scores and skip the comparison.
- **Review** if the versions match but a prediction, label, baseline or limit is missing, or the case IDs differ. A missing prediction is never a Clear.
- **Block** if a complete comparison shows more than one miss for this batch. The one-miss limit belongs to M01 only.

The default report should explain the decision without including these stories, labels or individual scores.

[Earlier zero-limit example](Three%20cases.md) · [Shared acceptance scenarios](../../../../openspec/changes/vendor-approval-workflow/specs/approval-workflow/spec.md)
