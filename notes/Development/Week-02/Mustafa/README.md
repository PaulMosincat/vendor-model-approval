# Mustafa · Week 02 · Test cases for the fraud model update

[Fixed transactions and predictions](cases.csv) · [Reproduce the checks](check_cases.py) · [Agreed rules](../../Week-01/README.md) · [Shared finish check](../README.md)

**Can two updates miss the same number of fraud cases and get different decisions?** Yes. In T05 the update misses two, just like the current model. In T10 it also misses two, but the current model missed only one. Both meet the bank’s limit. Only T05 earns approval.

These are synthetic test cases with expected predictions written in advance. They let us check the decision rules before the classifiers or screens exist.

## One comparison by hand · T10

The bank selects **SYN-10**, sets a maximum of **2 misses** and requests `fraud-v2`. The response reports `fraud-v2`, so **Simulated verification passes**. Both models have predictions for the same six labeled transactions.

| Case | Bank label | Current · fraud-v1 | Update · fraud-v2 | What changed? |
| --- | --- | --- | --- | --- |
| R001 | Fraud | Clear | Clear | Both miss it |
| R002 | Fraud | Flag | Clear | The update misses a case the current model caught |
| R003 | Fraud | Flag | Flag | Both catch it |
| R004 | Legitimate | Flag | Flag | Both raise a false alarm |
| R005 | Legitimate | Clear | Clear | Both correct |
| R006 | Legitimate | Clear | Clear | Both correct |

1. **Count misses.** Of three fraud cases, the current model catches two, so 3 − 2 = **1 miss**. The update catches one, so 3 − 1 = **2 misses**.
2. **Count false alarms.** Each model flags R004, the only legitimate transaction it flags. Both have **1 false alarm**.
3. **Apply the rules in order.** Two misses meet the maximum of two. The update still misses one more case than the current model.

> **Review** · Investigate why the update cleared R002 before recommending release.

## Expected results · T01–T11

Read each pair as **current → update**. The bank uses `fraud-v1` as the baseline and requests and receives `fraud-v2` unless a row says otherwise. All SYN batches have a limit of two unless the limit is deliberately removed. M01 has a limit of one.

### Complete comparisons

All rows below pass Simulated verification. Block first if the update exceeds the limit. Otherwise, an increase in either misses or false alarms requires Review. Approve when neither increases.

| Test | Batch | Misses | False alarms | Expected decision and reason |
| --- | --- | --- | --- | --- |
| T01 | SYN-01 | 1 → 0 | 1 → 1 | **Approve** · Catches all three fraud cases with no extra false alarms |
| T03 | SYN-100 | 1 → 4 | 0 → 0 | **Block** · Four misses exceed the limit by two. This takes priority over Review. |
| T05 | SYN-05 | 2 → 2 | 1 → 1 | **Approve** · At the limit with neither count higher |
| T10 | SYN-10 | 1 → 2 | 1 → 1 | **Review** · One additional miss despite meeting the limit |
| T11 | M01 | 2 → 0 | 1 → 3 | **Review** · Flagging every transaction also flags all three legitimate purchases |

**T03 cross-check.** Of 20 fraud cases among 100 transactions, the current model catches 19 (95%) and the update catches 16 (80%). The bank compares four misses with its limit of two.

**T11 control.** The original [M01](../../Week-01/Mustafa/Fraud%20rules.md) update misses C1 and falsely flags A2. It earns **Approve** with one miss and one false alarm. For T11 only, request and report `fraud-v2-all`, a proposed test version that flags all six rows. This keeps the original `fraud-v2` predictions intact.

### Comparisons that must stop

Start each test with a fresh copy of SYN-01. Apply only the change shown. Every row below has an evaluation result of **Not evaluated**. A skipped count must never appear as zero.

| Test | Change to the test input | Simulated verification | Expected decision and next action |
| --- | --- | --- | --- |
| T02 | Receive `fraud-v1` and its predictions instead of `fraud-v2` | Failed | **Block** · Request the correct version |
| T04 | Remove the baseline predictions | Passed | **Review** · Obtain the baseline for SYN-01 |
| T06 | Omit both the reported version and the baseline | Failed | **Block** · Resolve the missing version first |
| T07 | Replace R006 with R999 in the update only | Passed | **Review** · Reconcile IDs even though both sets contain six rows |
| T08a | Remove only the label for R002 | Passed | **Review** · Restore the missing label |
| T08b | Remove only the bank’s limit | Passed | **Review** · Obtain the configured limit |

### T09 · Switch from a performance block to a version block

Run T03, then switch to T02. Clear the previous comparison as soon as the selection changes. The second run should explain the wrong version. Check that the response, screen and new export contain no scores, counts or recall from either run. The old report belongs to T03.

**What stays private?** Before verification, show setup information only. On failure, withhold both models’ scores and all performance metrics. After a match, compare aggregate counts only with complete evidence. The default export omits raw transactions, labels and individual scores in every case. The rows above are for checking the examples.

## How to read the fixed data

The [CSV](cases.csv) contains **124 synthetic rows in five batches**. Select one batch at a time. Match by batch and case ID, never by row position. Each small batch has three fraud cases and three legitimate transactions.

| Columns | Meaning |
| --- | --- |
| `batch`, `id` | Together identify one transaction. IDs can repeat across batches. |
| `channel`, `amount_usd`, `new_device` | Synthetic transaction details. Amounts are whole US dollars. A new device is 1, a familiar device is 0. |
| `label` | Bank’s answer, held separately from model inputs. Fraud is 1 and legitimate is 0. |
| `baseline`, `update` | Expected predictions for `fraud-v1` and `fraud-v2`. Flag is 1 and Clear is 0. These columns are for checking results only. |

## Verification record

Run from the repository root with Python 3. The checker uses the standard library and the [Week 1 reference](../../Week-01/Paul/check_proposal.py).

```text
python -B notes/Development/Week-02/Mustafa/check_cases.py
```

- **Passed** · Three groups checked complete comparisons, stopped comparisons and the two T09 decisions. The four Week 1 reference groups also passed using Python 3.12.14.
- **Environment** · `python -m pytest -q` could not start through the Windows Python alias. The available standalone Python lacked pytest. The checks above ran directly.
- **Pending** · T09 still needs a browser and an exported report. Both partners approved the Week 2 test plan. No live classifier or interface was tested.
