import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_push_tracking_event():
    event = {
        "parcel_id": "PRC-TRACK-001",
        "timestamp": 1693232000,
        "location": {"lat": 37.7749, "lng": -122.4194},
        "event": "picked_up"
    }
    res = client.post("/tracking/push", json=event)
    assert res.status_code == 200
    assert res.json()["ok"] is True
