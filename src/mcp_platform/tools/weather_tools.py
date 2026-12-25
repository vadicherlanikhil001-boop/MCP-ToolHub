
"""WeatherAPI integration exposed as an MCP tool."""

from __future__ import annotations

import logging

import httpx

from mcp_platform.config import settings

logger = logging.getLogger(__name__)

WEATHER_API_URL = "https://api.weatherapi.com/v1/current.json"


async def get_current_weather(city: str) -> dict:
    """Get current weather conditions for a specified city."""

    if not settings.weather_api_key:
        return {"error": "WeatherAPI key is not configured."}

    if not city or not city.strip():
        return {"error": "City name cannot be empty."}

    params = {
        "key": settings.weather_api_key,
        "q": city.strip(),
        "aqi": "no",
    }

    try:
        async with httpx.AsyncClient(timeout=15.0) as client:
            response = await client.get(
                WEATHER_API_URL,
                params=params,
            )

        data = response.json()

        if response.is_error:
            error = data.get("error", {})
            return {
                "error": error.get(
                    "message",
                    f"WeatherAPI request failed: HTTP {response.status_code}",
                )
            }

        location = data["location"]
        current = data["current"]

        return {
            "location": location["name"],
            "region": location["region"],
            "country": location["country"],
            "temperature_c": current["temp_c"],
            "feels_like_c": current["feelslike_c"],
            "condition": current["condition"]["text"],
            "humidity": current["humidity"],
            "wind_kph": current["wind_kph"],
            "last_updated": current["last_updated"],
        }

    except httpx.TimeoutException:
        logger.warning("WeatherAPI request timed out.")
        return {"error": "WeatherAPI request timed out."}

    except httpx.RequestError:
        logger.exception("WeatherAPI connection failed.")
        return {"error": "Could not connect to WeatherAPI."}

    except (ValueError, KeyError):
        logger.exception("Unexpected WeatherAPI response.")
        return {"error": "Could not process the WeatherAPI response."}
