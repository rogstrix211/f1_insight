from fastapi import FastAPI
from app.api.v1.endpoints import telemetry

app = FastAPI(title="F1 Insight API", version="0.1.0")

app.include_router(telemetry.router, prefix="/api/v1/telemetry", tags=["Telemetry"])

@app.get("/")
async def root():
    return {"message": "Welcome to F1 Insight Backend API"}