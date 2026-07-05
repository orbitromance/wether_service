import base64
from datetime import datetime
from io import BytesIO

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
from flask import Flask, request, render_template

from open_meteo_plot import fetch_hourly_weather

app = Flask(__name__)


def build_plot_data_uri(times, temps):
    dates = [datetime.fromisoformat(t) for t in times]

    fig, ax = plt.subplots(figsize=(12, 5))
    ax.plot(dates, temps, marker="o", linestyle="-", color="#1f77b4")
    ax.set_title("Hourly Temperature Today")
    ax.set_xlabel("Time")
    ax.set_ylabel("Temperature (°C)")
    ax.xaxis.set_major_locator(mdates.HourLocator(interval=1))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M"))
    ax.grid(alpha=0.3)
    plt.xticks(rotation=45)
    fig.tight_layout()

    buffer = BytesIO()
    fig.savefig(buffer, format="png", dpi=150)
    plt.close(fig)

    encoded = base64.b64encode(buffer.getvalue()).decode("ascii")
    return f"data:image/png;base64,{encoded}"


@app.route('/', methods=['GET', 'POST'])
def index():
    image_data_uri = None
    error = None

    if request.method == 'POST':
        try:
            lat = float(request.form.get('latitude', '').strip())
            lon = float(request.form.get('longitude', '').strip())
        except Exception:
            error = 'Invalid latitude or longitude'
            return render_template('index.html', image_data_uri=None, error=error)

        tz = request.form.get('timezone') or 'Asia/Seoul'
        times, temps = fetch_hourly_weather(lat, lon, tz)
        if not times:
            error = 'No data returned from weather API'
            return render_template('index.html', image_data_uri=None, error=error)

        image_data_uri = build_plot_data_uri(times, temps)

    return render_template('index.html', image_data_uri=image_data_uri, error=error)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000, debug=True)
