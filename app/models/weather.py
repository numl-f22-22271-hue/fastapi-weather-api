import httpx
from pydantic import BaseModel


class CityRequest(BaseModel):
    city: str


class WeatherResponse(BaseModel):
    city: str
    country: str | None
    temperature: float
    wind_speed: float


async def fetch_weather(city: str) -> WeatherResponse | None:
    async with httpx.AsyncClient() as client:
        location_response = await client.get(
            "https://geocoding-api.open-meteo.com/v1/search",
            params={"name": city, "count": 1},
        )
        locations = location_response.json().get("results")

        if not locations:
            return None

        location = locations[0]
        weather_response = await client.get(
            "https://api.open-meteo.com/v1/forecast",
            params={
                "latitude": location["latitude"],
                "longitude": location["longitude"],
                "current_weather": True,
            },
        )
        weather = weather_response.json()["current_weather"]

        return WeatherResponse(
            city=location["name"],
            country=location.get("country"),
            temperature=weather["temperature"],
            wind_speed=weather["windspeed"],
        )
