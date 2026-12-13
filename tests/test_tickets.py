"""Starter pytest suite for Class 5 Mini Ticket Tracker."""

import sys
from pathlib import Path

from fastapi.testclient import TestClient

STARTER_ROOT = Path(__file__).resolve().parents[1]
if str(STARTER_ROOT) not in sys.path:
    sys.path.insert(0, str(STARTER_ROOT))

from app.main import create_app


def _make_client(tmp_path: Path) -> TestClient:
    app = create_app(db_path=tmp_path / "test_tickets.db")
    return TestClient(app)


def test_health(tmp_path: Path) -> None:
    client = _make_client(tmp_path)
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json() == {"status": "ok"}


def test_create_and_list_ticket(tmp_path: Path) -> None:
    client = _make_client(tmp_path)
    create_resp = client.post(
        "/tickets",
        json={"title": "Finish Class 5 starter", "description": "Implement PATCH", "priority": "high"},
    )
    assert create_resp.status_code == 201
    created = create_resp.json()
    assert created["title"] == "Finish Class 5 starter"
    assert created["status"] == "open"

    list_resp = client.get("/tickets")
    assert list_resp.status_code == 200
    items = list_resp.json()
    assert len(items) == 1
    assert items[0]["id"] == created["id"]


def test_update_ticket_status(tmp_path: Path) -> None:
    client = _make_client(tmp_path)
    created = client.post("/tickets", json={"title": "Update me"}).json()

    resp = client.patch(f"/tickets/{created['id']}", json={"status": "done"})
    assert resp.status_code == 200
    assert resp.json()["status"] == "done"


def test_create_ticket_invalid_priority(tmp_path: Path) -> None:
    client = _make_client(tmp_path)
    resp = client.post("/tickets", json={"title": "Bad priority", "priority": "critical"})
    assert resp.status_code == 422


def test_update_missing_ticket_returns_404(tmp_path: Path) -> None:
    client = _make_client(tmp_path)
    resp = client.patch("/tickets/9999", json={"status": "done"})
    assert resp.status_code == 404


def test_create_ticket_blank_title(tmp_path: Path) -> None:
    client = _make_client(tmp_path)
    resp = client.post("/tickets", json={"title": "   "})
    assert resp.status_code == 422


def test_update_ticket_invalid_status(tmp_path: Path) -> None:
    client = _make_client(tmp_path)
    created = client.post("/tickets", json={"title": "Invalid status"}).json()

    resp = client.patch(f"/tickets/{created['id']}", json={"status": "blocked"})
    assert resp.status_code == 422


def test_update_priority_preserves_status(tmp_path: Path) -> None:
    client = _make_client(tmp_path)
    created = client.post("/tickets", json={"title": "Partial update"}).json()

    client.patch(f"/tickets/{created['id']}", json={"status": "in_progress"})
    resp = client.patch(f"/tickets/{created['id']}", json={"priority": "high"})

    assert resp.status_code == 200
    assert resp.json()["priority"] == "high"
    assert resp.json()["status"] == "in_progress"
