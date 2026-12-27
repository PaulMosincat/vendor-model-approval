import pytest
from app import app


@pytest.fixture(autouse=True)
def isolated_history(tmp_path, monkeypatch):
    monkeypatch.setitem(app.config, "DATABASE", tmp_path / "test.sqlite3")
