"""Run the separate Flask entry point without changing the public demo's app."""
import subprocess
import sys
from pathlib import Path


def test_protected_workspace():
    subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "--tb=no", "check_access.py"],
        cwd=Path(__file__).resolve().parents[1],
        check=True,
    )
