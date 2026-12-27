"""Week 6 acceptance probe. Run from the repo root. Never change the source CSV."""
import csv
import re
import runpy
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[4]
WEEKS = ROOT / "notes/Development"
SOURCE = WEEKS / "Week-05/Mustafa/transactions.csv"


def check():
    sys.path.insert(0, str(ROOT))
    original_open = Path.open
    with TemporaryDirectory() as folder:
        altered = Path(folder) / SOURCE.name
        with SOURCE.open(encoding="utf-8-sig", newline="") as stream:
            rows = list(csv.DictReader(stream))
        # R001 is fraud. Removing failed sign-ins changes v2 from flag to miss.
        target, = [r for r in rows if (r["batch"], r["id"]) == ("SYN-01", "R001")]
        target["failed_logins_1h"] = "0"
        with altered.open("w", encoding="utf8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=rows[0])
            writer.writeheader()
            writer.writerows(rows)

        def redirected(path, *args, **kwargs):
            return original_open(altered if path.resolve() == SOURCE else path, *args, **kwargs)

        compare = runpy.run_path(str(WEEKS / "Week-06/Mustafa/comparison.py"))["run_batch"]
        from app import app
        import tempfile
        scratch = tempfile.TemporaryDirectory()
        app.config["DATABASE"] = scratch.name + "/probe.sqlite3"
        client = app.test_client()

        def sample():
            expected = compare("SYN-01", 2)["aggregate_counts"]["requested"]["misses"]
            response = client.post("/preview/debit-card-purchases")
            if response.status_code != 200:
                raise RuntimeError("Review endpoint unavailable")
            plain = " ".join(re.sub("<[^>]+>", " ", response.text).split())
            row = re.search(r"Missed fraud (\d+) (\d+)", plain)
            if not row:
                raise RuntimeError("Cannot find comparison row. Check output format.")
            return expected, int(row[2])

        before = sample()
        with patch.object(Path, "open", redirected):
            after = sample()
        print(f"Scorer misses {before[0]} -> {after[0]}; Flask misses {before[1]} -> {after[1]}")
        if (before[0], after[0]) != (0, 1):
            raise RuntimeError("Fixture no longer exercises the expected change")
        if before != (0, 0) or after != (1, 1):
            raise SystemExit("OPEN: Flask did not follow the changed input.")
        print("PASS: Flask tracked the change. Check version failures separately.")


if __name__ == "__main__":
    check()
