from pydantic import BaseModel

class Telemetry(BaseModel):
    driver: str
    lap: int
    sector_times: list[float]
    tire_wear: float
    timestamp: str