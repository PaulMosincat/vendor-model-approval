# Week 6 · Live Flask comparison

**Tested, awaiting joint review.** [Shared checks](../../Capabilities.md) · [Scoring module](../Mustafa/README.md)

Start the current checkout with `python -m flask --app app run --port 5056`. Open http://127.0.0.1:5056. Stop any older preview before using its port again.

The JSON files still supply review names, selected batches, versions and bank limits. Flask now gets predictions from the two scorecards, with deliberate synthetic controls for abnormal responses. Merchant payouts uses a flag-all test double. Version verification compares names only.

## Evidence

- [Changed-input check](check_live_input.py) temporarily redirects the scoring CSV to an altered copy. Removing failed sign-ins for one synthetic transaction changed update misses from zero to one. Before integration Flask stayed at zero. After integration it followed the scorer. The original data file is untouched.
- [Route tests](../../../../tests/test_desk.py) check all 12 responses and forbid comparison and release-rule calls when the reported version is missing or wrong. Changing the bank limit from two to four changes Card payments from Block to Review. The saved decision is ignored.
- Chrome showed four update misses on Card payments, then no comparison table for Online transfers · domestic. Keyboard and delayed-response checks passed. Repeat this sequence together before approval.

From the repository root run the following.

```powershell
python -B notes/Development/Week-06/Paul/check_live_input.py
python -m pytest -q tests notes/Development/Week-04/Paul/check_contract.py notes/Development/Week-04/Mustafa/test_handoff.py notes/Development/Week-05/Mustafa/test_classifiers.py notes/Development/Week-06/Mustafa/test_comparison.py
```

The focused run passed 30 tests and 113 subtests. The separate repository-wide suite still stops on five Whisper collection errors. Exports, manual accessibility testing and real proof verification remain open.
