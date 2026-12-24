# Earlier example · Zero limit

[Current M01 example](Fraud%20rules.md)


**Synthetic fraud label.** The bank assigns each fictional transaction a known answer before testing. A label of `1` means fraud and `0` means legitimate. The bank keeps these answers separate from the inputs the models see.

**Missed fraud.** Count one miss each time a model predicts legitimate (`0`) for a transaction labeled fraud (`1`). Flagging a legitimate transaction is a false alarm and adds no misses. After verification passes and the evidence is complete, count misses separately for each model on the same transactions.

**Limit owner.** The bank's risk team sets the maximum number of misses for the fixed batch before the test. The vendor cannot change it. The candidate meets this limit when its count is equal to or below the maximum. A missing limit requires Review.

Assume the version matches and the bank allows zero misses for this example.

| Synthetic transaction | Bank label | Current model | Proposed update |
| --- | --- | --- | --- |
| A | 1 | 1 | 1 |
| B | 1 | 1 | 0 |
| C | 0 | 0 | 1 |

The current model misses zero. The update misses B and raises a false alarm on C, so it misses one fraud case. One exceeds zero, so the decision is **Block**. If the update also flagged B, it would meet the zero limit but raise one false alarm against zero for the baseline. The decision would be **Review**.
