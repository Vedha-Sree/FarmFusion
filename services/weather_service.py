import os
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

WEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")


def get_weather(city: str) -> dict:
    """
    Fetch current weather from OpenWeather API.

    Returns:
        dict:
            {
                "city": str,
                "temperature": float,
                "humidity": int,
                "description": str,
                "wind_speed": float
            }
        OR
            {"error": str}
    """

    # ----------------------------
    # Validate API Key
    # ----------------------------
    if not WEATHER_API_KEY:
        return {"error": "Weather API key is missing. Check your .env file."}

    if not city:
        return {"error": "City name is required."}

    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": WEATHER_API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        data = response.json()

        if response.status_code != 200:
            return {
                "error": data.get("message", "Unable to fetch weather data.")
            }

        # ----------------------------
        # Normalize description
        # ----------------------------
        description = data["weather"][0]["description"].capitalize()

        return {
            "city": data["name"],
            "temperature": round(data["main"]["temp"], 1),
            "humidity": data["main"]["humidity"],
            "description": description,
            "wind_speed": round(data["wind"]["speed"], 1),
        }

    except requests.exceptions.Timeout:
        return {"error": "Weather service timeout. Please try again."}

    except requests.exceptions.ConnectionError:
        return {"error": "No internet connection."}

    except Exception:
        return {"error": "Unexpected error while fetching weather."}