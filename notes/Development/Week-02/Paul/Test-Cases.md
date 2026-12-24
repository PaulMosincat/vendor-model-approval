# Paul · What may the reviewer see?

[Week 2 case library](../README.md) · [Sources and priorities](../Sources.md)

## Visibility rules

Use the same decision record for the page and export. The Flask service should decide which fields to return before rendering HTML. Hidden elements and client-side filtering cannot keep a value out of the browser response.

| State | Show | Withhold |
| --- | --- | --- |
| Before a run | Synthetic batch ID, requested version, current version and configured limit | Prior report, prior decision, all results |
| Version mismatch or missing version | Requested and reported version or “missing”, Simulated verification failed, Block, reason and rerun action | All counts, predictions, per-case scores and performance comparisons |
| Matched but incomplete | Simulated verification passed, Review, missing evidence and corrective action | Partial results, incomplete counts and any implied approval |
| Matched and complete | Both versions, limit, both miss counts, both false-alarm counts, recommendation, reason and next action | Raw records, labels and individual scores |

For any finished run include its batch and run references, verification mode, outcome, applicable limit and decision reason in the report. Show **Not evaluated** on a skipped comparison. Zero is a measured count. Preserve the distinction between a missing limit and an explicit zero.

## Acceptance checks for the application

These checks are planned. They require the implemented interface or service.

| ID | Setup and action | Pass condition |
| --- | --- | --- |
| S01 · Wrong version | Use T02 and T06 with a distinctive synthetic score marker. Inspect the response, HTML and report. Instrument the evaluator in the test. | Marker and metric fields absent throughout. Evaluator invoked zero times. Missing version takes priority over missing baseline. |
| S02 · Logging | Use a synthetic marker in a case description. Trigger an incomplete comparison and an export. Inspect application logs and error messages. | No marker, input payload, labels or credentials. Proposed log fields are time, run ID, outcome and reason code. |
| S03 · Stale results | T09 starts with T03, then switches to T02. Inspect the page before the next run, the new response and the next download. Repeat with the first response delayed. | Old totals disappear on change. Export is unavailable until a current decision exists. A late response cannot replace the new decision. The new report contains no old counts. |
| S04 · Accessible status | Select T03, T04 and T10 using only the keyboard and a screen reader. | Visible focus is preserved. The user can hear the verification result, decision and reason without relying on color. |
| S05 · Bank controls | Try a synthetic response containing its own alternative threshold, then submit a batch with duplicate IDs. | Use only the bank’s preselected limit. A missing bank limit or duplicate case ID in a matched batch requires Review without counts. Request corrected evidence. |

## Worked response examples

**T02** — Simulated verification failed. Expected fraud-v2, received fraud-v1. Block. Performance not evaluated. Request a corrected run.

**T03** — Simulated verification passed. Block. Misses rose from one to four against a limit of two. False alarms stayed at zero. Ask the vendor to address the two excess misses.

**T10** — Simulated verification passed. Review. Misses rose from one to two, exactly at the bank limit. Investigate the additional miss before deciding.

Record the scenario, observed fields, actual result and reviewer in the [test template](../../../Testing/Test%20run%20template.md). Use synthetic data only.
