from fastapi import APIRouter

router = APIRouter()

@router.get("/")
async def get_telemetry():
    # Placeholder for fetching telemetry data
    return {"telemetry": "Sample telemetry data will appear here."}