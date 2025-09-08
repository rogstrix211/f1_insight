-- Example SQL to set up tables (customize for your needs)
CREATE TABLE IF NOT EXISTS telemetry (
    id SERIAL PRIMARY KEY,
    driver VARCHAR(50),
    lap INTEGER,
    sector_times FLOAT[],
    tire_wear FLOAT,
    timestamp TIMESTAMP
);