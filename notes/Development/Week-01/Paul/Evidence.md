# Week 1 · Evidence and pilot plan

[Proposal](Proposal.md) · [M01 source rows](../Mustafa/Fraud%20rules.md) · [Reference checks](check_proposal.py)

## What we can demonstrate

From the repository root, run

```powershell
python notes/Development/Week-01/Paul/check_proposal.py
```

| Check | Inputs | Expected result |
| --- | --- | --- |
| M01 and stress case | Read six rows directly from Mustafa's table | Two misses become one. False alarm moves from B2 to A2. Flagging all six still passes the single rule. |
| Complete examples | Construct synthetic predictions for T01, T03, T05 and the open policy question | T03 recall falls from 95% to 80%, a 15 percentage point drop. Four misses exceed two by two. Equality passes under the draft. |
| Stop conditions | T02, T04, T06, T07, both T08 variants and missing prediction | Wrong or absent version blocks before counting. Incomplete evidence after a match returns Review. Neither returns counts. |

These are three groups of reference checks. Only M01 reads actual table rows. The other cases use constructed data. This script does not train classifiers, call Flask or prove that responses omit scores. To test T09, run T03 then T02 in the same browser session and inspect the new response, page and download for stale values. That test is pending.

## Pilot plan

**Hypothesis** — A reviewer can reach and explain the correct action more reliably with one decision report than with separate version and performance records.

1. Ask a fraud operations lead and a model reviewer to describe their last vendor review, what evidence they requested, who signed off and where they spent time. Ask who owns a purchasing decision. Record anonymized observations only.
2. Prepare two comparable sets of synthetic cases covering approve, version block, performance block and missing evidence. Agree on expected answers before the exercise. Exclude unresolved policy cases from scored results.
3. Give each person both formats with different case sets. Reverse the order for the second reviewer. Record the decision, reason, next action, time and requests for clarification per case.
4. Treat any mistaken approval of a blocked case as a reason to revise the workflow. Compare correct explanations and time by reviewer. Show raw counts. Two reviewers can expose usability problems but cannot establish broad demand.
5. Ask whether the team would sponsor a second evaluation and what would need to change. Without a workflow gap or sponsor, revisit the customer problem before expanding the build.

**Questions still open** — What false-alarm burden is acceptable? Should worsening within the maximum trigger Review? Which team sets the limit for each batch? What evidence would a buyer require beyond a reported version string?

**Claims to avoid** — No customer interviews, bank adoption, revenue, loss reduction, security certification or measured production performance are established by these checks. The interface and report remain planned.

## Check record

All three reference test groups passed against the M01 table in e300aeb. The separate repository command `python -m pytest -q` stopped during collection in five optional Whisper test files. No application results are claimed.
