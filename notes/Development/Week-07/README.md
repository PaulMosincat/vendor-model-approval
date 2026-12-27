# Week 7 · How Merrowgate decides

**Tested · Joint approval pending** · [Paul](Paul/README.md) · [Mustafa](Mustafa/README.md) · [Week 8](../Week-08/README.md) · [Acceptance checks](../Capabilities.md#week-7--dynamic-recommendations)

Merrowgate helps a bank decide whether to use a vendor’s updated fraud detector. We test the old and new versions on the same fictional payments. A person makes the final release decision.

## Start with Card payments

Open **Vendor review → Card payments → Run comparison**. The current model misses one fraud case. The update misses four. The bank allows two. The reported version matches, so **Simulated verification passes**. The update still gets **Block** because it missed too much fraud.

Now run **Online transfers · domestic**. This time the version is wrong. The app blocks the update before it compares performance. You should see no counts. A matching name alone cannot prove which program ran.

## How to read the results

- **Missed fraud** means a fraudulent payment slipped through.
- **False alarm** means the model flagged a legitimate payment.
- **Approve** sends the update for human sign-off. **Review** asks someone to investigate. **Block** means keep the update out of use.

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

## Partner checks

- [ ] Paul switches from Card payments to Domestic transfers and confirms the previous figures disappear.
- [ ] Mustafa checks Mobile wallet payments against Contactless payments. Both updates reach the limit of two. Unchanged misses qualify for Approve, while a rise from one to two requires Review.
- [ ] Both record the observed outcomes and link the joint review in [Handoff](../../Handoff.md).

## Tools and evidence

[Launch instructions](../../Tools.md#run-merrowgate) · [Decision code](../../../app.py) · [Policy tests](../../../tests/test_week7.py) · [Missing response tests](../../../tests/test_missing_response.py)

Run from the repository root with pytest installed.

~~~powershell
python -m pytest -q tests/test_desk.py tests/test_week7.py tests/test_missing_response.py
~~~

The linked screenshots show the earlier Week 7 layout. Week 8 adds the bridge and saved history. The decision rules are unchanged.
