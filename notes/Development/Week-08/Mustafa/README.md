# Mustafa · Week 8 · Do the saved reviews match our calculations?

[Integrated tests](test_integrated_review.py) · [Paul’s implementation](../Paul/README.md) · [Shared walkthrough](../README.md) · [Week 2 answer key](../../Week-02/Mustafa/cases.csv)

**All 12 cases matched.** I checked the Flask result and the corresponding SQLite record against the hand counts. Four reviews also survived a full Flask restart in Chrome. Opening them again left the dashboard at four saved runs.

## Expected and observed results

Read each pair as current → update. The limit is two unless shown otherwise. A dash means the comparison stopped and SQLite stored **no metrics row** for that run. Zero means the model was evaluated and made no mistakes of that kind.

| Case | Expected misses | Expected false alarms | Expected decision | Observed in response and storage |
| --- | --- | --- | --- | --- |
| T01 · Debit cards | 1 → 0 | 1 → 1 | Approve | Approve · counts match |
| T02 · Domestic transfers | — | — | Block | Block · wrong version, no metrics |
| T03 · Card payments | 1 → 4 | 0 → 0 | Block | Block · counts match |
| T04 · Wire transfers | — | — | Review | Review · missing baseline, no metrics |
| T05 · Mobile wallet | 2 → 2 | 1 → 1 | Approve | Approve · counts match |
| T06 · Missing version and baseline | — | — | Block | Block · version failure first, no metrics |
| T07 · Different case IDs | — | — | Review | Review · no metrics |
| T08a · Missing label | — | — | Review | Review · no metrics |
| T08b · Missing limit | — | — | Review | Review · no metrics |
| T10 · Contactless | 1 → 2 | 1 → 1 | Review | Review · counts match |
| T11 · Merchant payouts, limit 1 | 2 → 0 | 1 → 3 | Review | Review · counts match |
| S05a · Duplicate ID | — | — | Review | Review · no metrics |

### Three hand calculations

- **Card payments.** Of 20 fraud cases, the current model caught 19 and the update caught 16. That leaves 20 − 19 = 1 and 20 − 16 = 4 misses. Four exceeds two by two. The version passed, but the bank should block the update.
- **Mobile wallet.** Of three fraud cases, the current model missed R001 and R002. The update missed R001 and R003. Both falsely flagged R004. Two misses meet the limit, and neither total rose. Approve for human sign-off.
- **Contactless.** The current model missed R001. The update missed R001 and R002. Both falsely flagged R004. The same two-miss limit applies, but the increase from one to two requires Review.

## Restart evidence

I opened About, ran the four cases in Chrome, stopped Flask, and started a fresh process with the same disposable database. In a new browser session I opened each result through History. All four IDs, reasons, recommendations and displayed counts matched the first session. These IDs identify the temporary test run only.

| Saved run ID | Case | Reopened result |
| --- | --- | --- |
| `58d41651-b8b0-4d5e-bd19-f8f4ff1f6b93` | Card payments | Block · four misses against two allowed |
| `68a1a0a6-e71a-47ef-8276-09866dbb52f6` | Domestic transfers | Block · requested fraud-v2, received fraud-v1 |
| `073948ef-f2aa-43dd-a537-3189a7d43887` | Wire transfers | Review · baseline missing |
| `dafb9869-229b-4ab2-92b7-fc5f30bfe6d6` | Mobile wallet | Approve · unchanged at the limit |

The automated restart test also compares the complete SQLite dump before and after reopening. A separate failure test points storage at a directory. Flask returned HTTP 503 without a run ID or decision.

## Who controls the data?

| Boundary | Current behavior and evidence |
| --- | --- |
| Browser → [Flask](../../../../app.py) | The browser selects a case. I submitted a limit of 99, a proposed Approve decision and a synthetic score marker. Flask used the configured limit and computed the recommendation. The marker did not appear in the response or database. |
| Flask → [SQLite](../../../../history.py) | The runs table stores the ID, timestamp, name, decision and summary. I checked the summary and setup keys. Only completed evaluations saved the four aggregate counts in metrics. No transaction rows, individual predictions, raw scores or labels were found in the inspected records. |
| SQLite → History | Reopening a saved ID reads the original record. The ID identifies a run and grants no authority. The local demo has no account ownership checks. Anyone with file access can read the database. Keep it synthetic and bound to loopback. |

### Proposed permissions for the account phase

These are proposals for joint review. A saved recommendation never authorizes deployment.

| Role | May do | Restrictions |
| --- | --- | --- |
| Submitter | Start a run and read their own summaries | Cannot set bank policy, approve a release or browse another submitter’s runs |
| Reviewer | Inspect assigned reviews, compare evidence and record a recommendation | No self-review or edits to original evidence |
| Administrator | Manage accounts, access assignments and storage | No routine access to case contents or release authority through this role |

After two-factor authentication arrives, keep older local history separate. No account automatically inherits it. Require verified ownership and a recorded migration decision before granting access. Enforce ownership on every server request, including direct history links.

## Reproduce the evidence

Tested development revision `7e8b734` plus this folder on Windows with Python 3.12.14, Flask 3.1.3, pytest 9.2.0 and Chrome. From the repository root:

```powershell
python -m pytest -q notes/Development/Week-08/Mustafa/test_integrated_review.py
python -m pytest -q
```

The focused file passed **14 tests**. The repository suite passed **59 tests and 89 subtests**, including those 14. Four earlier reference files outside standard discovery also passed 16 tests and 68 subtests using `--import-mode=importlib` to distinguish the two files named check_cases.py.

For the browser suite, use [Paul’s browser setup](../../Workflow.md#browser-checks) with a new temporary database, then run `node tests/review.cjs`. Keyboard navigation, stale responses, history filters and queue navigation passed. For the four-case walkthrough, use a separate empty database and follow the [restart steps](../README.md). No personal history was used.

**Pending** · Joint review with Paul and approval of the proposed permissions. The OpenSpec CLI was unavailable. No shared files or application code were changed.

## Cybersecurity follow-up · Check for accidental disclosure

Three additional checks passed on the Week 8 snapshot. The updated repository suite passed **62 tests and 89 subtests** with `python -m pytest -q`. The Week 8 file now contributes 17 tests.

- **Browser instructions.** Check the comparison response, dashboard, review form, history list and saved detail for `Cache-Control: no-store` and the existing Content Security Policy. These are header checks. See [OWASP HTTP Headers](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html).
- **Private model fields.** Put a recognizable synthetic marker in the model’s score and error fields. Run T03 with a matching version and T02 with the wrong version. The marker was absent from each result, dashboard, history list, reopened detail, logical SQLite dump and captured Python logs.

These tests detect regressions in existing protections. They do not prove that every field is safe or restrict who can access saved history. Account ownership and two-factor authentication remain separate work.
