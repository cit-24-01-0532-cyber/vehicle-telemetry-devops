from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class VehicleTelemetry(BaseModel):
    vehicle_id: str = Field(..., example="CAR-001")
    speed_kmh: float = Field(..., ge=0, le=300, example=65.5)
    rpm: int = Field(..., ge=0, le=10000, example=2400)
    engine_temp_c: float = Field(..., ge=-20, le=160, example=92.0)
    battery_voltage: float = Field(..., ge=0, le=20, example=13.8)
    fuel_level_pct: float = Field(..., ge=0, le=100, example=74.0)
    timestamp: Optional[datetime] = None


class PredictionResult(BaseModel):
    vehicle_id: str
    status: str  # "HEALTHY", "WARNING", "CRITICAL"
    risk_score: int
    alerts: list[str]
    recommended_action: str
