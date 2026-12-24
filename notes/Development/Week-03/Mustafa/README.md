![Linden Bay Bank](linden-bay.svg)

# Week 03 · Can a reviewer explain the decision?

**Mustafa Hasan** · [Week 3 brief](../README.md) · [Approved case library](../../Week-02/README.md) · [Visibility rules](../../Week-02/Paul/Test-Cases.md)

**Start with T03.** A reviewer sees **Passed** beside **Block**. The version matches, but the update missed four cases against a limit of two. The current model missed one. All three figures appear on the decision screen.

![T03 decision with a passing version check, baseline of one miss, update of four and bank limit of two](T03.png)

## Try the wireframe

Open [index.html](index.html) from a local checkout with [the logo](linden-bay.svg) in the same folder. GitHub displays the source. The previews below work directly on GitHub. Linden Bay Bank is fictional. The prototype uses only fixed, synthetic examples.

| View | Reviewer task | Where to look |
| --- | --- | --- |
| [W1 · Set up](setup.png) | Choose a case and confirm the bank’s requirements. | Bank settings shows the batch, baseline version, requested version and limit before any results appear. |
| [W2 · Verify](verification.png) | Did the vendor report the requested version? | Compare Requested and Reported in Run details. Simulated verification only compares names. |
| [W3 · Decide](T03.png) | What changed, and why does it matter? | Read the reason below the recommendation. Compare Baseline and Update across the same row. The limit is repeated below the table. |
| [W4 · Report](report.png) | Can someone explain the recommendation later? | Match the run ID, batch, versions, verification, limit, reason and next action. Use Print report for the current run. |

## Four cases to show together

| [T01 · Approve](T01.png) | [T02 · Block before evaluation](T02.png) |
| --- | --- |
| ![T01 approved with no missed fraud](T01.png) | ![T02 blocked with no counts](T02.png) |
| The update catches the one case the baseline missed. False alarms stay at one. | The bank asked for fraud-v2 and received fraud-v1. Request a corrected run. |
| **[T03 · Block after evaluation](T03.png)** | **[T04 · Review](T04.png)** |
| ![T03 blocked for exceeding the limit](T03.png) | ![T04 requests the missing baseline](T04.png) |
| The right version missed two more cases than allowed. Ask the vendor to improve it. | The current version is known, but its predictions are missing. Obtain the baseline before comparing. |

**Why the counts are withheld.** T02 and T04 both say **Not evaluated** and omit the comparison table. A zero would suggest that the model caught every fraud case. The reason tells the reviewer which evidence to request.

## Walkthrough record

The following observations matched the [Week 2 CSV expectations](../../Week-02/Mustafa/README.md). Counts read from baseline to update. A dash means the screen and report omitted the counts.

| Case | Version | Limit | Misses | False alarms | Observed decision and reason |
| --- | --- | ---: | --- | --- | --- |
| T01 | Passed | 2 | 1 → 0 | 1 → 1 | **Approve** · Fewer misses with no extra alarms |
| T02 | Failed | 2 | — | — | **Block** · Wrong version |
| T03 | Passed | 2 | 1 → 4 | 0 → 0 | **Block** · Above the maximum |
| T04 | Passed | 2 | — | — | **Review** · Baseline predictions missing |
| T05 | Passed | 2 | 2 → 2 | 1 → 1 | **Approve** · At the limit with no increase |
| T06 | Failed | 2 | — | — | **Block** · Missing version takes priority over missing baseline |
| T07 | Passed | 2 | — | — | **Review** · Different case IDs |
| T08a | Passed | 2 | — | — | **Review** · Missing bank label |
| T08b | Passed | Missing | — | — | **Review** · No bank limit configured |
| T09 | Passed → Failed | 2 | Cleared | Cleared | **Block** · Switching from T03 to T02 removes the old comparison |
| T10 | Passed | 2 | 1 → 2 | 1 → 1 | **Review** · Same limit as T05, but one additional miss |
| T11 | Passed | 1 | 2 → 0 | 1 → 3 | **Review** · Flagging every case increases false alarms |
| S05 · Duplicate ID | Passed | 2 | — | — | **Review** · Request unique IDs |

### How to repeat the checks

1. Open the prototype in Chrome. Select a case, then use Tab and Enter to run it. Read the version status before choosing **View decision**.
2. Point to the baseline, bank limit and decision reason. Open **View report** and compare both sets of counts with the row above. For skipped runs, check for **Not evaluated** in place of counts.
3. For T09, open the T03 report, choose **Change scenario**, then select T02. The previous report action disappears. Run T02 and confirm its report contains no SYN-100 comparison.
4. Repeat T03 at 320 CSS pixels. Run details move below the decision. The repeated limit keeps the threshold next to the counts.

**Checks performed** · Chrome with Playwright on Windows, using the Week 2 plan at revision 269b7a9. All 12 selectable cases matched the expected verification, decision and table values on W3 and W4. T09 cleared the prior result. All four T03 views fit at 320 CSS pixels without horizontal page scrolling. Print styling hid the navigation buttons.

The repository command `python -m pytest -q` could not start because the Windows Python alias was unavailable. The browser checks ran independently.

**Scope** · This is Mustafa’s companion wireframe. Paul’s Week 3 folder contained the assignment only at review time. The prototype contains example outcomes in its source. It cannot verify server-side withholding, delayed responses, logging, vendor limit overrides or real model behavior. Screen-reader testing, independent reviewer feedback and joint sign-off remain open.

**Question for Paul** · Without opening the case library, can you explain why T05 is approved and T10 needs review even though both updates miss two cases?
