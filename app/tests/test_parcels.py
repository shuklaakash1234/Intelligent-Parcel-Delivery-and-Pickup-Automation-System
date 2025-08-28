import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.models.parcel import ParcelScanResult

client = TestClient(app)

def test_root():
    res = client.get("/")
    assert res.status_code == 200
    data = res.json()
    assert data["status"] == "ok"

def test_parcel_create_and_get():
    fake_data = {
        "parcel_id": "PRC-TEST-001",
        "recognition_result": {
            "barcode_data": "1234567890123",
            "barcode_type": "EAN-13",
            "confidence_score": 0.99,
            "address_extracted": {
                "street": "123 Main St",
                "city": "San Francisco",
                "postal_code": "94102",
                "coordinates": [37.7749, -122.4194]
            },
            "processing_time_ms": 50
        }
    }
    # Create
    res = client.post("/parcels/", json=fake_data)
    assert res.status_code == 200
    assert res.json()["saved"] is True

    # Fetch
    res = client.get(f"/parcels/{fake_data['parcel_id']}")
    assert res.status_code == 200
    parsed = ParcelScanResult(**res.json())
    assert parsed.parcel_id == "PRC-TEST-001"
