from prometheus_client import Counter, Gauge, Histogram

TELEMETRY_REQUESTS_TOTAL = Counter(
    "vehicle_telemetry_requests_total",
    "Total telemetry payloads ingested",
    ["vehicle_id", "health_status"],
)

VEHICLE_ENGINE_TEMP = Gauge(
    "vehicle_engine_temperature_celsius",
    "Latest engine temperature per vehicle",
    ["vehicle_id"],
)

VEHICLE_SPEED = Gauge(
    "vehicle_speed_kmh",
    "Latest speed per vehicle",
    ["vehicle_id"],
)

VEHICLE_BATTERY_VOLTAGE = Gauge(
    "vehicle_battery_voltage",
    "Latest battery voltage per vehicle",
    ["vehicle_id"],
)

VEHICLE_RISK_SCORE = Gauge(
    "vehicle_maintenance_risk_score",
    "Calculated predictive maintenance risk score (0-100)",
    ["vehicle_id"],
)

INGESTION_LATENCY = Histogram(
    "telemetry_ingestion_latency_seconds",
    "Time spent processing telemetry payload",
)
