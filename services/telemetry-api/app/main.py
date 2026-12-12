from fastapi import FastAPI, Response
from fastapi.middleware.cors import CORSMiddleware
from prometheus_client import generate_latest, CONTENT_TYPE_LATEST
from datetime import datetime, timezone
import time

from app.schemas import VehicleTelemetry, PredictionResult
from app.predictor import evaluate_vehicle_health
from app.metrics import (
    TELEMETRY_REQUESTS_TOTAL,
    VEHICLE_ENGINE_TEMP,
    VEHICLE_SPEED,
    VEHICLE_BATTERY_VOLTAGE,
    VEHICLE_RISK_SCORE,
    INGESTION_LATENCY,
)

app = FastAPI(title="Connected Vehicle Telemetry & Predictive Maintenance API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

latest_fleet_state: dict[str, dict] = {}


@app.get("/health")
def health_check():
    return {"status": "ok", "service": "telemetry-api"}


@app.post("/api/v1/telemetry", response_model=PredictionResult)
def ingest_telemetry(payload: VehicleTelemetry):
    start_time = time.perf_counter()

    if payload.timestamp is None:
        payload.timestamp = datetime.now(timezone.utc)

    prediction = evaluate_vehicle_health(payload)

    TELEMETRY_REQUESTS_TOTAL.labels(
        vehicle_id=payload.vehicle_id, health_status=prediction.status
    ).inc()
    VEHICLE_ENGINE_TEMP.labels(vehicle_id=payload.vehicle_id).set(payload.engine_temp_c)
    VEHICLE_SPEED.labels(vehicle_id=payload.vehicle_id).set(payload.speed_kmh)
    VEHICLE_BATTERY_VOLTAGE.labels(vehicle_id=payload.vehicle_id).set(payload.battery_voltage)
    VEHICLE_RISK_SCORE.labels(vehicle_id=payload.vehicle_id).set(prediction.risk_score)

    latest_fleet_state[payload.vehicle_id] = {
        "telemetry": payload.model_dump(mode="json"),
        "prediction": prediction.model_dump(),
    }

    INGESTION_LATENCY.observe(time.perf_counter() - start_time)
    return prediction


@app.get("/api/v1/fleet")
def get_fleet_status():
    return {
        "total_vehicles": len(latest_fleet_state),
        "vehicles": list(latest_fleet_state.values()),
    }


@app.get("/metrics")
def metrics():
    return Response(content=generate_latest(), media_type=CONTENT_TYPE_LATEST)
