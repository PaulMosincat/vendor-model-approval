# Week 7 | Should the bank release the update?

**Implementation tested. Joint review pending.** [Paul](Paul/README.md) | [Mustafa](Mustafa/README.md) | [Workflow](../Workflow.md) | [Acceptance checks](../Capabilities.md#week-7--dynamic-recommendations)

A matching version lets the bank evaluate performance. It cannot authorize release on its own. Verification is simulated by comparing version strings. Approve sends a recommendation for human sign-off.

## Decision matrix

Read the rules from top to bottom. The first applicable rule wins. Follow the linked examples for actual Chrome captures.

| Synthetic case | Simulated verification | Recommendation | Why |
| --- | --- | --- | --- |
| [Domestic transfers](Paul/online-transfers-domestic.png) T02, ATM T06 | Failed | Block | Wrong or missing version. Skip comparison even if baseline is missing. Hide counts. |
| [Wire transfers](Paul/wire-transfers.png) T04, T07, T08a, T08b, S05a | Passed | Review | Missing baseline, unmatched transactions, missing label, missing limit or duplicate ID. Hide counts. |
| [Card payments](Paul/card-payments.png) T03 | Passed | Block | Four misses exceed the bank limit of two. |
| Contactless T10, [merchant payouts](Paul/merchant-payouts.png) T11 | Passed | Review | Misses rose from one to two or false alarms rose from one to three. Flagging every case fails this check. |
| Debit cards T01, [mobile wallet](Paul/mobile-wallet-payments.png) T05 | Passed | Approve | Misses fell or stayed at the limit without an increase in false alarms. |

## What changed

A missing vendor response used to trigger a server error. Four new failure cases now block without displaying a malformed version or any counts. The result labels the reason and includes the next action in the accessible description.

With the same four misses against one previously, raising the bank limit from two to four changes Block to Review. Two unchanged misses at a limit of two qualify for Approve. A vendor cannot set the bank limit.

## Partner review

Paul checks the counts disappear when switching from Card payments to Domestic transfers. Mustafa checks the two different results at the exact limit. Record joint approval here after both checks. [Test results](../../Handoff.md)
