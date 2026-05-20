import os
from datetime import datetime
from dotenv import load_dotenv
import requests

load_dotenv()


OPENWEATHER_BASE_URL = "https://api.openweathermap.org/data/2.5/weather"
DEFAULT_TIMEOUT = 10

class WeatherAPIError(Exception):
    """Custom exception for weather API errors."""
    pass


def get_api_key():
    api_key = os.getenv("OPENWEATHER_API_KEY")
    if not api_key:
        raise WeatherAPIError(
            "Environment variable OPENWEATHER_API_KEY belum diset."
        )
    return api_key


def fetch_weather(city_name: str) -> dict:
    if not city_name or not city_name.strip():
        raise WeatherAPIError("Nama kota tidak boleh kosong.")

    api_key = get_api_key()
    params = {
        "q": city_name.strip(),
        "appid": api_key,
        "units": "metric",
        "lang": "id",
    }

    try:
        response = requests.get(
            OPENWEATHER_BASE_URL, params=params, timeout=DEFAULT_TIMEOUT
        )
        response.raise_for_status()
    except requests.exceptions.HTTPError as exc:
        status_code = exc.response.status_code if exc.response else None
        if status_code == 401:
            raise WeatherAPIError(
                "API key tidak valid. Periksa OPENWEATHER_API_KEY."
            ) from exc
        if status_code == 404:
            raise WeatherAPIError(f"Kota '{city_name}' tidak ditemukan.") from exc
        raise WeatherAPIError(
            f"Gagal memanggil API cuaca: {status_code} {response.reason}"
        ) from exc
    except requests.exceptions.RequestException as exc:
        raise WeatherAPIError(
            "Terjadi masalah jaringan saat mengambil data cuaca."
        ) from exc

    return parse_weather_data(response.json())


def parse_weather_data(data: dict) -> dict:
    try:
        weather_description = data["weather"][0]["description"].capitalize()
        weather_main = data["weather"][0].get("main", "")
        weather_icon = data["weather"][0]["icon"]
        temperature = data["main"]["temp"]
        feels_like = data["main"].get("feels_like", temperature)
        pressure = data["main"].get("pressure", 0)
        humidity = data["main"]["humidity"]
        wind = data.get("wind", {})
        wind_speed = wind.get("speed", 0)
        wind_deg = wind.get("deg")
        visibility = data.get("visibility", 0)
        clouds = data.get("clouds", {}).get("all", 0)
        city = data.get("name", "Unknown")
        country = data.get("sys", {}).get("country", "")
        sunrise_ts = data.get("sys", {}).get("sunrise")
        sunset_ts = data.get("sys", {}).get("sunset")
        timezone_offset = data.get("timezone", 0)
        coord = data.get("coord", {})

        sunrise = (
            datetime.utcfromtimestamp(sunrise_ts + timezone_offset).strftime("%H:%M")
            if sunrise_ts is not None
            else "N/A"
        )
        sunset = (
            datetime.utcfromtimestamp(sunset_ts + timezone_offset).strftime("%H:%M")
            if sunset_ts is not None
            else "N/A"
        )
        wind_direction = _wind_direction(wind_deg) if wind_deg is not None else "-"
    except (KeyError, IndexError, TypeError) as exc:
        raise WeatherAPIError("Format data cuaca tidak sesuai.") from exc

    return {
        "city": city,
        "country": country,
        "temperature": temperature,
        "feels_like": feels_like,
        "pressure": pressure,
        "humidity": humidity,
        "visibility": visibility,
        "cloudiness": clouds,
        "sunrise": sunrise,
        "sunset": sunset,
        "wind_speed": wind_speed,
        "wind_direction": wind_direction,
        "weather_main": weather_main,
        "description": weather_description,
        "icon": weather_icon,
        "latitude": coord.get("lat"),
        "longitude": coord.get("lon"),
    }


def _wind_direction(degrees: float) -> str:
    directions = [
        "Utara",
        "Timur Laut",
        "Timur",
        "Tenggara",
        "Selatan",
        "Barat Daya",
        "Barat",
        "Barat Laut",
    ]
    index = int((degrees + 22.5) // 45) % 8
    return directions[index]
