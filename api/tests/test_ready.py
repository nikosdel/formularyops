from fastapi.testclient import TestClient

from app import db
from app.main import app

client = TestClient(app)


def test_ready_returns_200_when_database_answers(monkeypatch):
    monkeypatch.setattr(db, "is_available", lambda: True)

    response = client.get("/ready")

    assert response.status_code == 200
    assert response.json() == {"status": "ready"}


def test_ready_returns_503_when_database_is_down(monkeypatch):
    monkeypatch.setenv("PGHOST", "127.0.0.1")
    monkeypatch.setenv("PGPORT", "1")  # nothing listens here

    response = client.get("/ready")

    assert response.status_code == 503
    assert response.json() == {"status": "not ready", "database": "unavailable"}


def test_health_does_not_need_the_database(monkeypatch):
    monkeypatch.setattr(db, "is_available", lambda: False)

    assert client.get("/health").status_code == 200
