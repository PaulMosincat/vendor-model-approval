---
name: approval-demo-review
description: Verify changes to the vendor model approval demo that affect scenario results, score visibility, or the distinction between verification and approval.
---

# Review the approval demo

Run `python -m pytest -q`. If a change affects score visibility, inspect the rendered mismatch response for score values and evaluation metrics as well as the visible scores panel.

Check the three outcomes described in README.md against the route and template. A valid model version with a failed fraud threshold needs to show that verification passed and approval was blocked. Confirm that any new status or report labels the verification as simulated.

Report the command, results and any remaining gap.
