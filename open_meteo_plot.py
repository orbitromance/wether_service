import argparse
import json
import ssl
import urllib.request
from datetime import datetime
from zoneinfo import ZoneInfo

import matplotlib.pyplot as plt
import matplotlib.dates as mdates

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
    return times, temps


def plot_temperatures(times, temps, out_path="temperature_today.png"):
    # Parse ISO times to datetimes
    dates = [datetime.fromisoformat(t) for t in times]

    plt.figure(figsize=(12, 5))
    plt.plot(dates, temps, marker="o", linestyle="-", color="#1f77b4")
    plt.title("Hourly Temperature Today")
    plt.xlabel("Time")
    plt.ylabel("Temperature (°C)")

    ax = plt.gca()
    ax.xaxis.set_major_locator(mdates.HourLocator(interval=1))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M"))
    plt.grid(alpha=0.3)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(out_path, dpi=150)
    plt.close()
    print(f"Saved plot to {out_path}")


def main():
    parser = argparse.ArgumentParser(description="Fetch today's hourly weather and plot temperatures")
    parser.add_argument("--latitude", type=float, default=37.5665, help="Latitude (default: Seoul)")
    parser.add_argument("--longitude", type=float, default=126.9780, help="Longitude (default: Seoul)")
    parser.add_argument("--timezone", default="Asia/Seoul", help="Timezone (default: Asia/Seoul)")
    parser.add_argument("--out", default="temperature_today.png", help="Output PNG path")
    args = parser.parse_args()

    times, temps = fetch_hourly_weather(args.latitude, args.longitude, args.timezone)
    if not times or not temps:
        print("No data returned from API")
        return

    plot_temperatures(times, temps, args.out)


if __name__ == "__main__":
    main()
