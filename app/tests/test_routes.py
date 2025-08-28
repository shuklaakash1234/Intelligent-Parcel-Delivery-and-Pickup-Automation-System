from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_optimize_route():
    payload = {
        "route_id": "RT-001",
        "driver_id": "DRV-123",
        "start": {"lat": 37.7749, "lng": -122.4194},
        "stops": [
            {"stop_id": "S1", "coordinates": [37.7849, -122.4094]},
            {"stop_id": "S2", "coordinates": [37.7649, -122.4294]}
        ]
    }
    res = client.post("/routes/optimize", json=payload)
    assert res.status_code == 200
    data = res.json()
    assert data["route_id"] == "RT-001"
    assert len(data["assignments"]) == 2
