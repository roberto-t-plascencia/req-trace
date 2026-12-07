import json

import pytest
from fastapi.testclient import TestClient

from req_trace import api


@pytest.fixture
def client(monkeypatch):
    monkeypatch.setenv("WEBHOOK_SECRET", "test-secret")
    api._seen_events.clear()
    return TestClient(api.app)


def post(client, event, secret=b"test-secret"):
    body = json.dumps(event).encode()
    sig = api.compute_signature(secret, body)
    return client.post("/webhooks/spec-updated", content=body, headers={"X-Signature": sig})


def test_health(client):
    assert client.get("/health").json() == {"status": "ok"}


def test_accepts_signed_event(client):
    resp = post(client, {"id": "evt_1", "spec_path": "samples/charging_pad_spec.json"})
    assert resp.status_code == 200
    assert resp.json() == {"status": "accepted", "event_id": "evt_1"}


def test_rejects_bad_signature(client):
    assert post(client, {"id": "evt_2"}, secret=b"wrong").status_code == 401


def test_duplicate_event(client):
    post(client, {"id": "evt_3"})
    assert post(client, {"id": "evt_3"}).json() == {"status": "duplicate"}
