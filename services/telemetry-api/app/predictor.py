from app.schemas import VehicleTelemetry, PredictionResult


def evaluate_vehicle_health(data: VehicleTelemetry) -> PredictionResult:
    alerts = []
    risk_score = 0

    if data.engine_temp_c >= 115.0:
        alerts.append(f"CRITICAL: Engine overheating ({data.engine_temp_c}°C)")
        risk_score += 60
    elif data.engine_temp_c >= 102.0:
        alerts.append(f"WARNING: Elevated engine temperature ({data.engine_temp_c}°C)")
        risk_score += 30

    if data.battery_voltage < 11.8:
        alerts.append(f"CRITICAL: Low battery/alternator voltage ({data.battery_voltage}V)")
        risk_score += 40
    elif data.battery_voltage < 12.4:
        alerts.append(f"WARNING: Battery voltage dropping ({data.battery_voltage}V)")
        risk_score += 20

    if data.rpm > 5500 and data.speed_kmh < 40:
        alerts.append(f"WARNING: High RPM ({data.rpm}) at low speed ({data.speed_kmh} km/h)")
        risk_score += 25

    if data.fuel_level_pct <= 10.0:
        alerts.append(f"WARNING: Low fuel level ({data.fuel_level_pct}%)")
        risk_score += 10

    risk_score = min(risk_score, 100)

    if risk_score >= 60:
        status = "CRITICAL"
        action = "Stop vehicle safely and inspect cooling/electrical system immediately."
    elif risk_score >= 25:
        status = "WARNING"
        action = "Schedule preventive maintenance check within 48 hours."
    else:
        status = "HEALTHY"
        action = "All telemetry parameters within normal operating range."

    return PredictionResult(
        vehicle_id=data.vehicle_id,
        status=status,
        risk_score=risk_score,
        alerts=alerts,
        recommended_action=action,
    )
