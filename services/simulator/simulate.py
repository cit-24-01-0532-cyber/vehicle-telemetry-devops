import os
import time
import random
import requests
from datetime import datetime, timezone

API_URL = os.getenv("TELEMETRY_API_URL", "http://localhost:8000/api/v1/telemetry")
NUM_VEHICLES = int(os.getenv("NUM_VEHICLES", "10"))
INTERVAL_SECONDS = float(os.getenv("INTERVAL_SECONDS", "2.0"))

VEHICLES = [f"CAR-{str(i).zfill(3)}" for i in range(1, NUM_VEHICLES + 1)]


def generate_telemetry(vehicle_id: str) -> dict:
    # 12% chance of simulating an anomaly (overheat or battery issue)
    anomaly = random.random() < 0.12

    if anomaly:
        engine_temp = round(random.uniform(104.0, 126.0), 1)
        battery_voltage = round(random.uniform(11.1, 12.2), 2)
        rpm = random.randint(4500, 6800)
        speed = round(random.uniform(20.0, 110.0), 1)
    else:
        engine_temp = round(random.uniform(82.0, 98.0), 1)
        battery_voltage = round(random.uniform(13.2, 14.4), 2)
        rpm = random.randint(1200, 3500)
        speed = round(random.uniform(0.0, 100.0), 1)

    return {
        "vehicle_id": vehicle_id,
        "speed_kmh": speed,
        "rpm": rpm,
        "engine_temp_c": engine_temp,
        "battery_voltage": battery_voltage,
        "fuel_level_pct": round(random.uniform(8.0, 95.0), 1),
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }


def main():
    print(f"Starting Vehicle Telemetry Simulator -> {API_URL} ({NUM_VEHICLES} vehicles)")
    while True:
        for vid in VEHICLES:
            payload = generate_telemetry(vid)
            try:
                res = requests.post(API_URL, json=payload, timeout=3)
                if res.status_code == 200:
                    data = res.json()
                    print(f"[{vid}] Temp: {payload['engine_temp_c']}°C | Status: {data['status']} (Risk: {data['risk_score']})")
                else:
                    print(f"[{vid}] API Error: {res.status_code}")
            except Exception as e:
                print(f"[{vid}] Connection failed: {e}")
        time.sleep(INTERVAL_SECONDS)


if __name__ == "__main__":
    main()