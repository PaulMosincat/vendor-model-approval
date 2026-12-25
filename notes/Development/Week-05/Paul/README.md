# Week 5 · Merrowgate review desk

**Paul’s Flask screen is approved in the [joint review](../README.md).** The app previews [12 fixed Week 4 records](../../Week-04/README.md). It does not score transactions, prove which model ran or deploy updates.

![Merrowgate review queue](preview.png)

## Launch from the repository root

```powershell
python -m pip install -r requirements.txt
python -m flask --app app run --port 5055
```

Open [Merrowgate](http://127.0.0.1:5055) with JavaScript enabled. Stop Flask with Ctrl+C.

## Partner walkthrough

1. Choose Card payments. Check the current model, requested version and limit before running. No results should appear yet.
2. Press Enter in the desktop list or use Run comparison. Simulated verification passes but the release is blocked. Four misses exceed the bank limit of two.
3. Switch to Online transfers · domestic. The old result disappears. Run again. The version fails and the table is absent.
4. Try Wire transfers for Review without counts and Debit card purchases for Approve. Rerun to see a fresh ID.
5. On mobile use the dropdown and button. With a keyboard use Skip to review, Tab to the list, arrow keys, then Tab and Space. Focus moves to the recommendation.

Domestic, regional and international distinguish the three identically named transfer examples T02, T07 and T08a. These are display aliases only.

## Design and checks

Two Antigravity Swarm workers reviewed a short design brief. One proposed precedence and fresh-ID tests. The other proposed keyboard transitions to withheld results. Claude recommended a skip link, decision focus and separate verification and release labels. The initial view follows the approved setup-only rule.

Run `python -m pytest -q tests` with pytest installed. For optional Chrome checks install playwright-core and axe-core in a temporary folder, set NODE_PATH to its node_modules directory and run `node tests/review.cjs` with Flask running. The test browser bypasses CSP to inject axe.

Keyboard selection, incomplete evidence, late responses and narrow layouts passed. Automated scans found no violations in three sampled states. Manual screen-reader testing is open. Week 6 still needs the live simulated gate and performance evaluation.

**For Mustafa** · Check the walkthrough against the two versioned classifiers before Week 6 integration.
