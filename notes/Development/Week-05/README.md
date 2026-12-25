# Week 5 · The review screen and classifiers work separately

**Joint approval recorded.** Paul confirmed that both partners approved Week 5. The local screen opens and both classifiers reproduce their scores. [Week 6](../Week-06/README.md) connects the two.

[Weeks 1–5 progress](../Progress.md) · [Field agreement](../Week-04/README.md) · [Launch the preview](Paul/README.md) · [Scoring evidence](Mustafa/README.md)

## What we built

| Owner | Delivered | How to check it |
| --- | --- | --- |
| Paul | A local Flask screen with 12 named synthetic reviews, keyboard controls and separate verification and release outcomes | Select Card payments, run it, then switch to Wire transfers. The old counts disappear before the new result arrives. |
| Mustafa | Two versioned fraud scorecards and 124 synthetic transactions across five batches | Run both versions twice. The same transaction receives the same score from the same version, even if rows are reordered. |

![Merrowgate review setup](Paul/preview.png)

## One example ties the work together

For Card payments, the bank allows two missed fraud cases. The current model misses one and the proposed update misses four. The review shows **Simulated verification passed** and **Block**. The names match, but the update exceeds the limit by two.

The screen currently reads that answer from a fixed Week 4 record. The separate scoring tests reproduce the counts from synthetic transactions. Week 6 must demonstrate that the application computes the answer from the models themselves.

| Batch | Current misses → update misses | Expected outcome |
| --- | --- | --- |
| Debit card purchases | 1 → 0 | Approve |
| Card payments | 1 → 4 | Block above the limit |
| Mobile wallet payments | 2 → 2 | Approve at the limit |
| Contactless payments | 1 → 2 | Review because misses increased |

The 50-point cutoff flags an individual transaction. The bank’s missed-fraud limit applies to the entire batch. The flag-everything case remains a separate test example.

## Evidence behind approval

The combined test run passed **20 tests and 77 subtests**. The two models produced 248 flags matching the reference cases. Browser checks also covered keyboard selection, delayed responses and narrow screens. Manual screen-reader verification remains open.

```powershell
python -m pytest -q tests notes/Development/Week-04/Paul/check_contract.py notes/Development/Week-04/Mustafa/test_handoff.py notes/Development/Week-05/Mustafa/test_classifiers.py
```

The separate repository-wide command `python -m pytest -q` stopped during collection in five Whisper test files. The focused result applies only to the listed suites.

## Week 6 handoff

- **Paul** checks the reported version before calling the evaluator. A missing or wrong version must block without sending counts or scores to the browser.
- **Mustafa** compares the two sets of predictions with the bank’s labels on identical transaction IDs, then counts misses and false alarms.
- **Together** demonstrate a matching run reaching evaluation and a mismatched run making zero evaluator calls. Inspect the actual response as well as the visible page.
