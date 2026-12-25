# Week 5 · Two ways to flag a transaction

[Transactions](transactions.csv) · [Classifiers](classifiers.py) · [Tests](test_classifiers.py) · [Approved handoff](../../Week-04/README.md)

**Mustafa Hasan · Scoring** — The same $48 gift card purchase scores 35 with the current model and 60 with the update. Why? The update puts more weight on three recent failed sign-ins. Both versions flag a transaction at 50 points or higher.

## Run locally

From the repository root, run these commands with Python 3.12. Both use only the standard library. The first lists the number of transactions scored by each version. The second runs six tests.

```powershell
python -B notes/Development/Week-05/Mustafa/classifiers.py
python -B notes/Development/Week-05/Mustafa/test_classifiers.py
```

## What the models see

The five batches contain **124 synthetic transactions**. Each keeps its [Week 2](../../Week-02/Mustafa/cases.csv) batch, case ID, channel, whole-dollar amount and new-device indicator. IDs associate predictions with records. They never contribute points.

Two fictional activity counts complete the examples. `prior_payments_10m` counts earlier payments during the preceding ten minutes. `failed_logins_1h` counts unsuccessful sign-ins during the preceding hour. Neither includes the current payment.

The two $620 transfers in M01 originally had identical model inputs. B1 now has two failed sign-ins and B2 has none. This lets the update distinguish them without using their IDs. The activity values were chosen to reproduce the agreed scenarios. Matching those answers demonstrates repeatability only. It provides no independent evidence of real-world accuracy.

## How the scores work

Both versions are fixed, rule-based classifiers. They require no training, network, random seed or clock. Each starts at zero, adds the points below and caps the total at 100.

| Input | Current · fraud-v1 | Update · fraud-v2 |
| --- | ---: | ---: |
| Each prior payment in ten minutes | 10 | 5 |
| Each failed sign-in in one hour | 5 | 15 |
| New device | 5 | 5 |
| Amount of $500 or more | 5 | 5 |
| Gift card purchase | 5 | 5 |

**M01 · A1 by hand.** The $48 gift card purchase uses a new device, so both versions start with 10 context points. There was one prior payment and there were three failed sign-ins.

| Version | Calculation | Prediction |
| --- | --- | --- |
| fraud-v1 | 10 + 1 × 10 + 3 × 5 = **35** | Clear (0) |
| fraud-v2 | 10 + 1 × 5 + 3 × 15 = **60** | Flag (1) |

Risk points are not probabilities. The 50-point cutoff applies to one transaction. The bank’s missed-fraud limit applies later to a complete batch and never enters either classifier.

## Private handoff to Paul

From this folder, the following Python calls produce the two inputs for the [Week 4 reference comparison](../../Week-04/Mustafa/test_handoff.py).

```python
from classifiers import model_response

baseline = model_response("SYN-10", "fraud-v1")
bank_baseline = dict(baseline["rows"])
response = model_response("SYN-10", "fraud-v2")
```

Each response contains only `version` and `rows`, a list of [case ID, integer flag] pairs. Keep both responses on the server. Use `predict(batch_id, version)` for internal score checks. Only the tests read the old answer key. The UI still requires the separate verification and decision steps before showing any performance figures.

The T11 flag-all response remains a deliberate Week 2 test double. It is outside these two versions. Unknown versions and batches raise an error instead of silently selecting a different model.

## What passed

The six tests passed with Python 3.12.14. All 248 flags matched the Week 2 expectations. Every integer score matched after a second call, a fresh Python process and a reversal of the CSV rows. A fixed digest detects score changes even when the flags stay the same. The tests also cover the cutoff, invalid inputs, duplicate IDs and the private handoff.

| Week 4 comparison | Baseline misses | Update misses | Reference result |
| --- | ---: | ---: | --- |
| T01 · SYN-01 | 1 | 0 | Approve |
| T03 · SYN-100 | 1 | 4 | Block |
| T05 · SYN-05 | 2 | 2 | Approve |
| T10 · SYN-10 | 1 | 2 | Review |

The reference comparison uses predictions from the new classifiers. [Joint review](../README.md) is complete. Flask integration remains open. The repository-wide command `python -m pytest -q` could not start through the Windows Python alias. The standalone interpreter lacked pytest, so the six tests ran directly with unittest.
