# Week 6 · Compare two models on the same transactions

**Mustafa Hasan** · [Comparison code](comparison.py) · [Eight tests](test_comparison.py) · [Approved field agreement](../../Week-04/README.md)

On the 100 synthetic card payments, the bank labeled 20 as fraud. The current model caught 19 and missed **1**. The update caught 16 and missed **4**. That is three more misses than the baseline and two above the bank’s limit.

## Reproduce the comparison

From the repository root, run these commands with Python 3.12. No extra packages are needed.

```powershell
python -B notes/Development/Week-06/Mustafa/comparison.py
python -B notes/Development/Week-06/Mustafa/test_comparison.py
```

The first command runs [both Week 5 classifiers](../../Week-05/Mustafa/classifiers.py) on all five batches. Only the batch, case ID and bank label come from the [Week 2 CSV](../../Week-02/Mustafa/cases.csv). The two saved prediction columns are ignored.

| Batch | Bank limit | Baseline misses | Update misses | Baseline false alarms | Update false alarms |
| --- | ---: | ---: | ---: | ---: | ---: |
| SYN-01 · Debit card purchases | 2 | 1 | 0 | 1 | 1 |
| SYN-100 · Card payments | 2 | 1 | 4 | 0 | 0 |
| SYN-05 · Mobile wallet payments | 2 | 2 | 2 | 1 | 1 |
| SYN-10 · Contactless payments | 2 | 1 | 2 | 1 | 1 |
| M01 · Original six cases | 1 | 2 | 1 | 1 | 1 |

A **miss** is a fraud case the model cleared. A **false alarm** is a legitimate transaction it flagged. For example, in SYN-10 both models missed R001. Only the update missed R002. Both raised a false alarm on R004. T11 uses a separate flag-all test response, so its results differ from the ordinary M01 run above.

## Connecting the screen

- For a local comparison, call `run_batch("SYN-100", 2)`. For a supplied response, call `evaluate(batch_id, limit, requested, labels, baseline, candidate)`. Supply the bank’s own limit. Zero is valid.
- Use `bank_labels(batch_id)` for the labels and `model_batch(batch_id, version)` for each model. Each private input carries its source batch ID and ID/value pairs. Preserve the source batch when passing results between components. Different batches can reuse the same transaction IDs.
- **Simulated verification** compares version names. Missing or unequal names stop before `compare_verified`. After a match, incomplete evidence returns a reason and **Not evaluated**. Neither path includes counts.
- Both models and the labels must cover exactly the bank’s selected transaction IDs once each. Row order may vary. The code checks the original roster too, so even a shared omission stops the comparison.
- Use the returned `aggregate_counts.baseline` and `aggregate_counts.requested` only when evaluated. Each contains `misses` and `false_alarms`. Keep all input rows private. This partial result feeds the later decision and report steps.

## Checks and next step

On development revision 579e131, all eight Week 6 tests passed with standalone Python 3.12.14. Six Week 5 classifier tests and ten Week 4 contract tests also passed. Tests cover reordered and duplicate rows, incomplete data, cross-batch substitutions, version failures with zero comparison calls, and a second run with no stale counts.

The repository-wide command `python -m pytest -q` could not start through the Windows alias. The standalone interpreter lacked pytest. The checks ran directly with unittest.

**Joint check pending** · Connect the Flask preview to the live comparison. Run T03 followed by T02 and inspect the actual HTTP response and visible page. T03 should show one miss versus four. T02 should show no performance data.
