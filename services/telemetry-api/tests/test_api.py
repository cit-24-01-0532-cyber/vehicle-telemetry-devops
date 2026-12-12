from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health():
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json()["status"] == "ok"


def test_healthy_telemetry():
    payload = {
        "vehicle_id": "CAR-101",
        "speed_kmh": 60.0,
        "rpm": 2200,
        "engine_temp_c": 90.0,
        "battery_voltage": 13.9,
        "fuel_level_pct": 80.0,
    }
    res = client.post("/api/v1/telemetry", json=payload)
    assert res.status_code == 200
    data = res.json()
    assert data["status"] == "HEALTHY"
    assert data["risk_score"] == 0


def test_critical_overheat_telemetry():
    payload = {
        "vehicle_id": "CAR-999",
        "speed_kmh": 85.0,
        "rpm": 4100,
        "engine_temp_c": 122.5,
        "battery_voltage": 11.2,
        "fuel_level_pct": 45.0,
    }
    res = client.post("/api/v1/telemetry", json=payload)
    assert res.status_code == 200
    data = res.json()
    assert data["status"] == "CRITICAL"
    assert data["risk_score"] >= 60
    assert len(data["alerts"]) >= 2
