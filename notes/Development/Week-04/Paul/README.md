# Week 4 · What the reviewer receives

**Paul’s draft for Mustafa’s review** · [Shared handoff](../README.md) · [Visibility rules](../../Week-02/Paul/Test-Cases.md) · [Week 3 design](../../Week-03/README.md)

**Two updates can both be blocked for different reasons.** If the vendor reports the wrong version, ask for a corrected run and show no performance figures. If the version matches but four fraud cases were missed against a limit of two, show the comparison so the reviewer can explain the block.

The local Flask service prepares one decision record for the screen, print view and JSON download. The browser never receives individual predictions, scores, labels or transaction rows. These are synthetic examples. **Simulated verification** compares version names only. It cannot establish which model actually ran.

## Before a run

Show only the selected review name, synthetic flag, batch ID, baseline and requested versions, and the bank’s read-only limit. Clear old results and disable print and download on selection change or rerun. Keep the active request ID and selected setup together. Each run gets a fresh UUID, including after reload. The service echoes this ID. It identifies a request and grants no access.

## Finished response

These proposed JSON names follow [Merrowgate’s export](../../Week-03/Paul/index.html). Read a dot as a nested field. Every row is required except the conditional counts. Do not add extra fields.

| Field | Type and meaning |
| --- | --- |
| synthetic | Boolean true. Keep the synthetic data notice visible. |
| review | Nonempty display name, such as Online bank transfers. |
| run_id, batch_id | UUID string for this run and nonempty reference to the selected synthetic batch. |
| versions.baseline | Current model name. A known name does not guarantee baseline predictions exist. |
| versions.requested, versions.reported | Exact version strings. Normalize absent or blank names to JSON null and display Missing. Never treat two missing names as a match. |
| verification.mode | Literal Simulated verification. |
| verification.status | Match displays Passed. Mismatch and Missing display Failed. Use Missing if either name is absent. |
| bank_miss_limit | Bank-supplied nonnegative integer or null if unavailable. Zero is a real limit. Ignore vendor overrides. |
| evaluation_status | Evaluated or Not evaluated. |
| aggregate_counts | Only when Evaluated. Both baseline and requested contain integer misses and false_alarms, each at least zero. Otherwise omit this key entirely. |
| decision | Approve, Block or Review. A recommendation never deploys a model. |
| reason, next_action | Nonempty reviewer-facing text from controlled messages. Explain the deciding rule and what to do next. Never echo raw vendor errors. |

## Failed verification example

```json
{
  "synthetic": true,
  "review": "Online bank transfers",
  "run_id": "acac29dc-a579-4c62-bd53-b56bfbd0c47d",
  "batch_id": "SYN-01",
  "versions": {
    "baseline": "fraud-v1",
    "requested": "fraud-v2",
    "reported": "fraud-v1"
  },
  "verification": {
    "mode": "Simulated verification",
    "status": "Mismatch"
  },
  "bank_miss_limit": 2,
  "evaluation_status": "Not evaluated",
  "decision": "Block",
  "reason": "The bank requested fraud-v2 and received fraud-v1.",
  "next_action": "Request a new run with fraud-v2."
}
```

Stop before calling the evaluator. Even if the baseline is also missing, the version failure wins. The bank limit above is a setting, not a measured count. A failure report may be exported after the current response is accepted. Omit all metrics from the response itself, HTML, hidden fields and report.

## Acceptance examples

[Open the JSON examples](examples.json) · The outer keys are test names only. Each value is a separate finished response.

| Case | Evidence | Expected UI and report |
| --- | --- | --- |
| T02 / T06 | Wrong version / missing reported version and baseline | Failed · Block · Not evaluated. Request the correct version. |
| T04 / T08b / S05a | Matching version but missing baseline, absent limit or duplicate case ID | Passed · Review · Not evaluated. Request corrected evidence. |
| T03 | Misses rise from 1 to 4, bank limit 2 | Passed · Block. Explain the two excess misses. |
| T10 / T11 | Misses rise within the limit / false alarms rise | Passed · Review. Identify which measure got worse. |
| T01 / T05 | Improvement / unchanged at the limit | Passed · Approve. Send to the human reviewer. |

Evaluate in table order. Other incomplete evidence includes missing labels or different case IDs. Once evaluated, an above-limit result takes precedence over increased false alarms.

## Integration checks still required

- Reject a stale run ID even if the batch is identical. Also compare batch, requested version, baseline and bank limit against the active setup. Switch T03 to T02 and deliver T03 last. Only T02 may remain visible or downloadable.
- On timeout, malformed response or contradictory fields, show a retry message, clear results and disable export. A service error has no model recommendation.
- Instrument the service to prove zero evaluator calls on T02 and T06. Check raw response, rendered page, logs and exports for a synthetic score marker. Announce verification, decision and reason to assistive technology.
- Run `python -B notes/Development/Week-04/Paul/check_contract.py` from the repository root. This checks the examples and malformed variants only. It cannot establish service behavior.

**For Mustafa** · Confirm the baseline and requested count names, the missing-value convention, and whether the report can reuse this record. Map your prediction fixtures to the examples. Record agreement in the [shared handoff](../README.md) before treating the field names as final.
