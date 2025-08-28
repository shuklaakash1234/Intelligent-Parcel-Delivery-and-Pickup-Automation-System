from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_audit_record_cycle():
    req = {
        "parcel_id": "PRC-AUDIT-001",
        "event": "picked_up",
        "actor": "driver_1",
        "chain_of_custody": ["warehouse", "driver_1"]
    }

    # Record audit
    res = client.post("/audit/record", json=req)
    assert res.status_code == 200
    record = res.json()
    assert record["parcel_id"] == "PRC-AUDIT-001"
    assert "blockchain_hash" in record

    # Get audit
    res = client.get("/audit/PRC-AUDIT-001")
    assert res.status_code == 200
    data = res.json()
    assert data["parcel_id"] == "PRC-AUDIT-001"
