import requests
import csv
import time
import os
from datetime import datetime

# Test settings
INTERVAL_SECONDS = 20
ROUNDS = 3

API_URL = "https://air-quality-api.open-meteo.com/v1/air-quality"

CITIES = {
    "Ahmedabad": (23.03, 72.58),
    "Surat": (21.17, 72.83),
    "Vadodara": (22.31, 73.18),
    "Rajkot": (22.30, 70.80),
    "Mumbai": (19.08, 72.88),
    "Delhi": (28.61, 77.21),
    "Pune": (18.52, 73.86),
    "Bengaluru": (12.97, 77.59),
    "Chennai": (13.08, 80.27),
    "Kolkata": (22.57, 88.36)
}

OUTPUT_FILE = "aqi_history.csv"


def run_once():

    now = datetime.now()

    hour_index = now.hour

    rows = []

    for city, coordinates in CITIES.items():

        latitude, longitude = coordinates

        params = {
            "latitude": latitude,
            "longitude": longitude,
            "hourly": "pm2_5",
            "forecast_days": 1,
            "timezone": "Asia/Kolkata"
        }

        response = requests.get(API_URL, params=params)

        data = response.json()

        hourly_values = data["hourly"]["pm2_5"]

        pm2_5 = hourly_values[hour_index]

        rows.append([
            now.strftime("%Y-%m-%d %H:%M:%S"),
            city,
            pm2_5
        ])

    file_exists = (
        os.path.exists(OUTPUT_FILE)
        and os.path.getsize(OUTPUT_FILE) > 0
    )

    with open(OUTPUT_FILE, "a", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        if not file_exists:
            writer.writerow(["timestamp", "city", "pm2_5"])

        writer.writerows(rows)

    print(f"Saved {len(rows)} city records.")


# Run three rounds for testing
if __name__ == "__main__":

    for round_number in range(ROUNDS):

        print(f"\nRound {round_number + 1}/{ROUNDS}")

        run_once()

        if round_number < ROUNDS - 1:
            time.sleep(INTERVAL_SECONDS)