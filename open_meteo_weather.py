import argparse
import json
import ssl
import urllib.request
from datetime import datetime
from zoneinfo import ZoneInfo

WEATHER_CODES = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Depositing rime fog",
    51: "Light drizzle",
    53: "Moderate drizzle",
    55: "Dense drizzle",
    61: "Slight rain",
    63: "Moderate rain",
    65: "Heavy rain",
    71: "Slight snow fall",
    73: "Moderate snow fall",
    75: "Heavy snow fall",
    95: "Thunderstorm",
    96: "Thunderstorm with slight hail",
    97: "Thunderstorm with heavy hail",
}


def fetch_hourly_weather(latitude, longitude, timezone_name="Asia/Seoul"):
    now = datetime.now(ZoneInfo(timezone_name))
    today = now.strftime("%Y-%m-%d")

    url = (
        "https://api.open-meteo.com/v1/forecast"
        f"?latitude={latitude}"
        f"&longitude={longitude}"
        "&hourly=temperature_2m,precipitation_probability,weather_code"
        f"&timezone={timezone_name}"
        f"&start_date={today}"
        f"&end_date={today}"
    )

    context = ssl._create_unverified_context()
    with urllib.request.urlopen(url, context=context) as response:
        data = json.loads(response.read().decode("utf-8"))

    hourly = data.get("hourly", {})
    times = hourly.get("time", [])
    temps = hourly.get("temperature_2m", [])
    precip_probs = hourly.get("precipitation_probability", [])
    weather_codes = hourly.get("weather_code", [])

    if not times:
        raise RuntimeError("No hourly data returned from the API")

    print(f"Weather for {today} ({timezone_name})")
    print("-" * 70)
    for time, temp, precip, code in zip(times, temps, precip_probs, weather_codes):
        weather_desc = WEATHER_CODES.get(code, "Unknown")
        print(f"{time} | temp: {temp:.1f}°C | precip: {precip}% | weather: {weather_desc}")


def main():
    parser = argparse.ArgumentParser(description="Fetch today's hourly weather from Open-Meteo")
    parser.add_argument("--latitude", type=float, default=37.5665, help="Latitude (default: Seoul)")
    parser.add_argument("--longitude", type=float, default=126.9780, help="Longitude (default: Seoul)")
    parser.add_argument("--timezone", default="Asia/Seoul", help="Timezone (default: Asia/Seoul)")
    args = parser.parse_args()

    fetch_hourly_weather(args.latitude, args.longitude, args.timezone)


if __name__ == "__main__":
    main()
