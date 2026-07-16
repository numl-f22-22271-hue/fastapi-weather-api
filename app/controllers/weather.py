from pathlib import Path

from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse

from ..models.weather import CityRequest, WeatherResponse, fetch_weather

router = APIRouter()
VIEW = Path(__file__).resolve().parents[1] / "views" / "index.html"


@router.get("/", include_in_schema=False)
def home():
    return FileResponse(VIEW)


@router.post("/weather", response_model=WeatherResponse)
async def weather(data: CityRequest):
    result = await fetch_weather(data.city)

    if result is None:
        raise HTTPException(status_code=404, detail="City not found")

    return result
