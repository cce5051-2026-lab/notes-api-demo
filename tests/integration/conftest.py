import pytest
from fastapi.testclient import TestClient

from app.main import app


@pytest.fixture
def client(tmp_path, monkeypatch):
    """A test client that talks to a fresh, empty database for each test."""
    monkeypatch.setenv("NOTES_DB", str(tmp_path / "test.db"))
    with TestClient(app) as test_client:  # starts the app, which creates the table
        yield test_client
