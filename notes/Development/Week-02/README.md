# Week 2 · What should a bank reviewer see?

[Week 1 rules](../Week-01/README.md) · [Paul’s security checks](Paul/Test-Cases.md) · [Mustafa’s cases](Mustafa/README.md) · [Sources](Sources.md)

**Finding.** Two updates can both receive **Block** and require different responses. If the vendor reports the wrong version, the reviewer needs a corrected run and should see no performance figures. If the right version misses four fraud cases against a limit of two, the reviewer needs those figures to explain why the update failed.

**Status.** Week 2 planning complete. Paul confirmed joint approval of the case table, visibility rules and S05 safeguards. The team tested the decision rules with synthetic predictions. The application, browser and export checks are still pending.

## How the two assignments fit together

**Paul** defined what the screen and report may reveal at each step. Before a run, show only the setup. A version mismatch stops evaluation. Missing evidence after a match requires **Review**. In either case, withhold counts and display **Not evaluated**. Zero would imply a measurement.

**Mustafa** supplied [124 synthetic transactions across five batches](Mustafa/cases.csv). The bank sets the limit before testing. Each model is checked against the same labeled cases. A missed fraud is a fraudulent transaction cleared by the model. A false alarm is a legitimate transaction flagged as fraud.

## What the comparisons show

Counts run from current model → update. The missed-fraud limit is two except for T11, where it is one.

| Test | Misses | False alarms | Decision |
| --- | --- | --- | --- |
| T01 · Passing control | 1 → 0 | 1 → 1 | Approve |
| T03 · Above limit | 1 → 4 | 0 → 0 | Block |
| T05 · At limit | 2 → 2 | 1 → 1 | Approve |
| T10 · More misses | 1 → 2 | 1 → 1 | Review |
| T11 · Flag every case | 2 → 0 | 1 → 3 | Review |

**Why the baseline matters.** T05 and T10 both end at two misses. Only T10 gets worse. T11 catches every fraud case, but it also flags every legitimate purchase. Both regressions require a person to investigate. Exceeding the missed-fraud limit takes priority and blocks the update.

**When to stop.** T02 and T06 block a wrong or missing version. T04, T07 and T08 require review when the baseline, matching case IDs, labels or limit are unavailable. T09 checks that switching from T03 to T02 clears the previous result, including the download.

## Evidence and limits

[Paul’s reference checks](Paul/check_cases.py) and [Mustafa’s CSV checks](Mustafa/check_cases.py) passed all eight Week 2 reference test groups. Both use the same Week 1 decision function. Paul’s examples use zero false alarms per model in T01, T05 and T10. Mustafa’s use one per model. The count stays unchanged in both sets, so the recommendations agree. The table and wireframes use the CSV values.

[Banking guidance and security sources](Sources.md) explain the rationale for vendor validation, manual review and restricted logging. The thresholds come from the team’s [Week 1 agreement](https://github.com/PaulMosincat/vendor-model-approval/issues/5). **Simulated verification** compares version names and cannot prove which model ran.

## Approved safeguards and Week 3 handoff

[S05 evidence](Sources.md) · After a version match, duplicate IDs within one batch require **Review** without counts. A wrong version still blocks first. The bank alone supplies the limit. In the reference checks, four misses still **Block** against the bank’s limit of two when the vendor submits 99. With no bank limit, the same response requires **Review**.

- Use the shared CSV values for the wireframes.
- Use the [wireframes](../Week-03/README.md) to show setup, verification, the decision and the report. Show aggregate counts only for complete comparisons. Keep raw records, labels and individual scores out of the report.
- See the [approval record](../../Handoff.md). Leave browser, export, logging and accessibility checks open until implementation.