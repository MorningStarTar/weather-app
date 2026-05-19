import os
from dotenv import load_dotenv;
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
        weather_icon = data["weather"][0]["icon"]
        temperature = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        city = data.get("name", "Unknown")
        country = data.get("sys", {}).get("country", "")
    except (KeyError, IndexError, TypeError) as exc:
        raise WeatherAPIError("Format data cuaca tidak sesuai.") from exc

    return {
        "city": city,
        "country": country,
        "temperature": temperature,
        "description": weather_description,
        "humidity": humidity,
        "icon": weather_icon,
    }
