# Week 8 · Connected workspace

[All weeks](../README.md) · [Handoff](../../Handoff.md)

| Owner | Assignment |
| --- | --- |
| [Paul](Paul/README.md) | Build dashboard, review navigation and SQLite history. Handle delayed responses and failed saves. |
| [Mustafa](Mustafa/README.md) | Map browser, Flask and storage trust boundaries. Define access roles and verify saved fields against hand counts. |

## Shared finish check

Restart Flask. Reopen Approve, Review and both Block paths. Version failures have no metrics. A failed request clears stale data.

Joint approval pending. Record test results, remaining risks and the review link here.

[Local history proposal](../../../openspec/changes/local-review-history/proposal.md) · [Storage tests](../../../tests/test_history.py) · [Browser checks](../../../tests/review.cjs)

Run python -m flask --app app run after installing requirements. Select Vendor review, run Card payments and open History. Repeat with Domestic transfers. Confirm the failed check shows no counts. Restart and reopen both records. Test data only.
