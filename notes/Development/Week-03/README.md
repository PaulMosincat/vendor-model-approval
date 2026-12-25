# Week 3 · Choosing a design for vendor model review

**Joint review complete.** Paul Mosincat confirmed that he and Mustafa Hasan agree to close Week 3. Both original designs remain available. The combined layout below is a recommendation for implementation.

[All weeks](../README.md) · [Decision rules](../Week-01/README.md) · [Approved cases](../Week-02/README.md) · [Week 4 handoff](../Week-04/README.md)

## Recommended direction

**Use Paul’s Merrowgate dashboard as the foundation.** Bring in Mustafa’s four-step guide, side-by-side comparison table, run details, plain-language reasoning and printable report. Keep Paul’s descriptive review names, bank-limit marker and JSON download.

Show the recommendation and its reason together so a reviewer can see why a matching version can still be blocked. Use the four steps to show progress without requiring a separate click for each step.

## What should the reviewer understand in ten seconds?

**Block the card payments update.** The vendor reported the requested version. The current model missed one fraud case, the update missed four, and the bank allows two. Ask the vendor to correct the update and rerun it.

That explanation is the strongest test of the design. A reviewer should be able to give it without knowing a test ID, interpreting a color or switching screens.

| [Paul · Merrowgate Desk](Paul/README.md) | [Mustafa · Linden Bay Bank](Mustafa/README.md) |
| --- | --- |
| ![Merrowgate dashboard with the bank limit marked on the bars](Paul/dashboard.png) | ![Linden Bay decision table and run details](Mustafa/T03.png) |
| The chart shows how far the update crossed the limit. | The reason gives all three numbers together. The table lets a reviewer check them. |

## Where we agree

Both designs separate **Simulated verification** from the release recommendation. A version match permits the next check. It cannot prove which model ran. Both use synthetic examples, distinguish missed fraud from false alarms, explain the next action and provide a report for the current run. Neither deploys a model.

Keep the same evidence rule everywhere. If verification fails or evidence is incomplete, show **Not evaluated** and omit performance counts from the screen, printout and download. A zero would imply the model was measured.

## What to keep, combine or leave out

| Choice | Paul’s approach | Mustafa’s approach | Recommendation and reason |
| --- | --- | --- | --- |
| Entry point | Opens a completed card review | Starts with setup | Keep Merrowgate as the workspace. Label a completed example clearly. A new review starts with setup only, so nobody mistakes old results for a fresh run. |
| Navigation | Dashboard, queue, reports and bank policy | Set up, verify, decide and report | Keep the queue and policy access. Use the four steps as a compact progress guide inside a review. Remove compulsory clicks between verification and decision. |
| Names | Payment types such as Wire transfers | Test IDs and names such as Missing baseline | Use payment names in the queue. Keep test IDs in QA notes. Remove week labels and outcome hints from setup. Retain run and batch IDs in details and reports. |
| Decision | Large recommendation and threshold chart | Compact status, plain explanation and next action | Lead with the action and Mustafa’s three-number explanation. Place the version result beside it with its own label. Avoid repeating the verdict in a second banner. |
| Evidence | Bars show the amount beyond the limit | Baseline and update share a table with a separate run panel | Use one accessible table with a limit marker in the missed-fraud row. Keep exact values in text. Drop decorative bars for two zero false-alarm counts. |
| Report | Preview and JSON download | Preview and print | Keep both outputs in one report view. Make View report the primary action after a run. Clear both outputs when the selection changes. |
| Identity | Merrowgate product branding | Linden Bay bank branding | Use one product logo. Keep the bank name only if it identifies the reviewing organization. Remove the second logo and development footer. Keep Synthetic data visible. |

## How to check the combined design

| Select in Merrowgate | Cross-check in Linden Bay | What the reviewer should see |
| --- | --- | --- |
| Debit card purchases | [Passing update](Mustafa/T01.png) | **Approve** · Misses fall from one to zero. False alarms stay at one. |
| Online bank transfers | [Wrong version](Mustafa/T02.png) | **Block** · Request the correct version. No counts. |
| Card payments | [Above limit](Mustafa/T03.png) | **Block** · Verification passed. Four misses exceed the limit of two. Show counts. |
| Wire transfers | [Missing baseline](Mustafa/T04.png) | **Review** · Obtain the current model’s results. No counts. |

**Why two misses can lead to different decisions.** Mobile wallet payments stays at two misses and qualifies for approval. Contactless payments rises from one to two and needs review. Both meet the limit. The baseline explains the difference. Merchant payouts also needs review because false alarms rise from one to three even though misses fall to zero.

**Switching check.** Open Card payments, then select Online bank transfers. Before running it, confirm the old decision, counts and report disappear. After running it, confirm the version mismatch blocks evaluation. Check both print and JSON for stale counts once the outputs are combined.

## Handoff

Paul supplied the [interactive dashboard](Paul/index.html) and [keyboard notes](Paul/README.md). Mustafa supplied the [guided review](Mustafa/index.html), [walkthrough](Mustafa/README.md) and [print preview](Mustafa/report.png). This joint decision supersedes earlier pending sign-off notes in the individual folders.

In Week 4, **Paul** defines the response fields for each state, including what must be absent on failure. **Mustafa** maps the baseline, predictions and report fields to expected outcomes. Together, check the four examples above against the same response format.

This review compares the two HTML designs and their recorded results. It does not establish server-side data protection or accessibility conformance. Keyboard and screen-reader checks on the combined layout remain open.
