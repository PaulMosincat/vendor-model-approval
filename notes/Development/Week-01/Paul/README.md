# Paul · Week 01 · Write down the decision

[Week 1 findings](../README.md) · [All weeks](../../README.md)

Define how the reviewer distinguishes a version mismatch from a performance failure and what action follows each.

[Review the combined draft](../../Week%201.md) · [Decision tree](https://github.com/PaulMosincat/vendor-model-approval/blob/development/openspec/changes/vendor-approval-workflow/proposal.md#decision-tree)

## Week 1 deliverables

[Proposal and decision tree](Proposal.md)

[Evidence, checks and pilot plan](Evidence.md)

Research summary based on the original submission at [97a39d2](https://github.com/PaulMosincat/vendor-model-approval/commit/97a39d2). Record agreed changes in the [combined OpenSpec proposal](https://github.com/PaulMosincat/vendor-model-approval/blob/development/openspec/changes/vendor-approval-workflow/proposal.md).

## Four outcomes to check with Mustafa

| Case | Version check | Performance | Required explanation |
| --- | --- | --- | --- |
| T02 | Failed | Not evaluated | Block. Request the right version and withhold scores. |
| T04 | Passed | Incomplete | Review. Obtain the missing baseline. |
| T03 | Passed | 4 misses, maximum 2 | Block. The update exceeds the limit by 2. |
| T05 | Passed | 2 misses, maximum 2 | Approve under the inclusive rule. |

**Policy choice.** Keep T05 separate from a case where misses rise from 1 to 2. Both meet the same maximum, but only the latter worsens. A proposed safeguard would send that increase to Review after checking the hard limit. Record the decision in [joint review #5](https://github.com/PaulMosincat/vendor-model-approval/issues/5). The current tests still expect approval under the original rule.

## Progress

- [x] Deliverable linked above.
- [x] [Record the planning checks and their limits](Evidence.md).
- [ ] Ask Mustafa to review and link the review.
