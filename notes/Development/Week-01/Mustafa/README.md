# Mustafa · Week 01 · How the bank counts missed fraud

[Week 1 presentation](../README.md) · [Paul’s proposal](../Paul/Proposal.md) · [All weeks](../../README.md)

## [M01 · Six transactions, three pairs](Fraud%20rules.md)

Two gift cards, two transfers and two transit fares. Each pair has the same price, but only one transaction was authorized. Follow the [counting diagram](Fraud%20rules.md#what-counts-as-a-miss) to see which cases each model missed.

| Bank rule for M01 | Current model | Proposed update | Recommendation |
| --- | --- | --- | --- |
| At most 1 miss | 2 misses | 1 miss | **Approve** at the limit |

M01 is a separate worked example. It leaves the shared T03 scenario and its two-miss limit unchanged.

## Review with Paul

- [x] Check all six predictions per model against the bank labels. The update misses C1. A2 is a false alarm.
- [ ] Confirm the example limit and discuss whether worsening within a limit should trigger Review.

[Earlier zero-limit example](Three%20cases.md) · [Original submission](https://github.com/PaulMosincat/vendor-model-approval/pull/2) · [Combined review](../../Week%201.md)
