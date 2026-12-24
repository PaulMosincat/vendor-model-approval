# Week 2 · What should a bank reviewer see?

[Paul’s security cases](Paul/Test-Cases.md) · [Mustafa’s independent review](Mustafa/README.md) · [Banking sources](Sources.md) · [Week 1 rules](../Week-01/README.md) · [All weeks](../README.md)

**Week 2 objective** — Turn the [approved decision rules](https://github.com/PaulMosincat/vendor-model-approval/issues/5) into repeatable examples for the wireframes. Each partner should be able to predict the result, explain the reason and name the information the bank must withhold.

**Status** — Working draft. The reference cases below give both partners a common starting point. Mustafa’s independent batch, reconciliation of differences and joint approval remain open. No transaction was processed by a bank or trained model.

## The problem

A reviewer sees **Block** twice. In the first run, the vendor reported the wrong version. In the second, the requested version missed four fraud cases against a maximum of two. Showing the same information for both would mislead the reviewer. The first run has no usable performance result. The second needs the counts to explain the rejection.

## Proposed solution

Show verification, evidence completeness and performance as separate steps. Stop at the first failed prerequisite. The bank retains the release decision. **Simulated verification** compares version names and cannot prove what ran.

| What happened | What the reviewer sees | What to do |
| --- | --- | --- |
| Wrong or missing version | Block · performance not evaluated | Request the correct run |
| Matching version, missing evidence | Review · name the missing item, no counts | Obtain comparable evidence |
| Update exceeds the limit | Block · show counts and excess | Request improvements |
| Within limit but misses or false alarms rise | Review · show which count rose | Investigate the trade-off |
| Within limit and neither rises | Approve · show both comparisons | Record the recommendation |

**Why these controls?** [Banking guidance and product examples](Sources.md) support checking vendor performance, documenting decisions and directing unusual cases to people. Our team chose the thresholds and the rules above. They are demo acceptance criteria, not regulatory thresholds.

## Shared case library

Each row uses synthetic inputs. **Current → update** compares the two models on the same case IDs. A dash means the comparison must be withheld. Every limit is two except T11 (one) and T08b (missing). The requested model is `fraud-v2`, the baseline is `fraud-v1`.

| ID | Change to test | Misses | False alarms | Expected result |
| --- | --- | --- | --- | --- |
| T01 | Passing control | 1 → 0 | 0 → 0 | Approve |
| T02 | Vendor reports v1 | — | — | Block · mismatched version |
| T03 | SYN-100 regression | 1 → 4 | 0 → 0 | Block · two over limit |
| T04 | No baseline | — | — | Review · restore baseline |
| T05 | Unchanged at maximum | 2 → 2 | 0 → 0 | Approve |
| T06 | Missing version and baseline | — | — | Block · version check takes priority |
| T07 | Same row count, one different ID | — | — | Review · reconcile IDs |
| T08a | One missing label | — | — | Review · obtain label |
| T08b | Limit missing | — | — | Review · obtain bank rule |
| T09 | Switch from T03 to T02 | — | — | Block · clear older results and export |
| T10 | More misses at maximum | 1 → 2 | 0 → 0 | Review · misses rose |
| T11 | Flag every M01 case | 2 → 0 | 1 → 3 | Review · false alarms rose |

### What changes the decision?

**T05 versus T10.** Both updates miss two cases against a limit of two. T05 starts at two. T10 starts at one. A screen that shows the candidate count alone cannot explain why only T10 goes to manual review.

**T11 by hand.** In [M01](../Week-01/Mustafa/Fraud%20rules.md), the baseline clears A1 and C1, both fraud, and flags B2, a legitimate transfer. The stress variant flags all six cases. It catches the three fraud cases but also flags A2, B2 and C2. False alarms rise by two. This changes the result from the original M01 approval to **Review**.

## What we checked

Run the [reference checks](Paul/check_cases.py) from the repository root with Python. No extra packages are needed.

```powershell
python notes/Development/Week-02/Paul/check_cases.py
```

The script supplies fixed inputs to the Week 1 reference function and checks the decision and count availability. It also checks false-alarm arithmetic. T09 needs a browser. [Paul’s checks](Paul/Test-Cases.md) describe the later inspection of responses, reports and logs. No browser security property follows from passing these calculations.

## What goes into the Week 3 wireframes?

| View | Required detail | Use these cases |
| --- | --- | --- |
| W1 · Setup | Batch, expected version, bank limit, reset on change | T01, T09 |
| W2 · Verification | Simulated label, expected and reported names, explicit stop | T02, T06 |
| W3 · Decision | Reason, next action, comparable counts only when allowed | T03–T05, T07, T08a/b, T10, T11 |
| W4 · Report | Same run and reason as W3, no case-level data | All outcomes, especially T09 |

## Joint finish check

- [x] Paul documented the information allowed at each step and proposed negative tests.
- [ ] Mustafa adds an independently calculated batch and expected outcomes in [his folder](Mustafa/README.md).
- [ ] Both compare predictions with the table above, record disagreements and resolve them against the approved rules.
- [ ] Each partner explains T02 versus T03 and T05 versus T10 without consulting the answer column. Record the review in the [handoff](../../Handoff.md) before [Week 3](../Week-03/README.md).

| Comparison | Paul’s submission | Mustafa’s submission | Joint decision |
| --- | --- | --- | --- |
| What can the reviewer see? | [Visibility rules](Paul/Test-Cases.md) | Pending | Pending |
| Which result should each batch produce? | [Reference cases](Paul/check_cases.py) | Pending | Pending |
| Which additional safeguards belong in the demo? | [Priorities](Sources.md) | Pending | Pending |
