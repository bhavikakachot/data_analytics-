```python
import requests
import csv
import os
import time
from datetime import datetime

API_URL = "https://air-quality-api.open-meteo.com/v1/air-quality"

OUTPUT_FILE = "aqi_history.csv"
ERROR_LOG = "aqi_errors.log"

INTERVAL_SECONDS = 20
ROUNDS = 3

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


def log_error(message):

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(ERROR_LOG, "a", encoding="utf-8") as file:
        file.write(f"{timestamp} - {message}\n")


def fetch_city(lat, lon, retries=3):

    params = {
        "latitude": lat,
        "longitude": lon,
        "hourly": "pm2_5",
        "forecast_days": 1,
        "timezone": "Asia/Kolkata"
    }

    for attempt in range(retries):

        try:

            response = requests.get(
                API_URL,
                params=params,
                timeout=10
            )

            if response.status_code == 429:

                log_error(
                    f"HTTP 429 - Attempt {attempt + 1}"
                )

                if attempt < retries - 1:
                    time.sleep(2 ** attempt)
                    continue

                return None

            response.raise_for_status()

            data = response.json()

            return data["hourly"]["pm2_5"]

        except requests.RequestException as error:

            log_error(
                f"RequestException - Attempt {attempt + 1}: {error}"
            )

            if attempt < retries - 1:
                time.sleep(2 ** attempt)
                continue

            return None

        except (KeyError, TypeError, ValueError) as error:

            log_error(f"Invalid API response: {error}")
            return None

    return None


def run_once():

    now = datetime.now()

    hour_index = now.hour

    rows = []

    for city, (lat, lon) in CITIES.items():

        hourly_values = fetch_city(lat, lon)

        if hourly_values is None:
            continue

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

    if rows:

        with open(OUTPUT_FILE, "a", newline="", encoding="utf-8") as file:

            writer = csv.writer(file)

            if not file_exists:
                writer.writerow([
                    "timestamp",
                    "city",
                    "pm2_5"
                ])

            writer.writerows(rows)

    print(f"Saved {len(rows)} city records.")


def test_failures():

    global API_URL

    original_url = API_URL

    try:

        # Test 1: Invalid hourly variable (HTTP 400)

        API_URL = (
            "https://air-quality-api.open-meteo.com/v1/air-quality"
        )

        params = {
            "latitude": 23.03,
            "longitude": 72.58,
            "hourly": "not_a_variable",
            "forecast_days": 1,
            "timezone": "Asia/Kolkata"
        }

        try:

            response = requests.get(
                API_URL,
                params=params,
                timeout=10
            )

            response.raise_for_status()

        except requests.RequestException as error:

            log_error(f"Test HTTP 400: {error}")

        # Test 2: Unreachable host

        API_URL = (
            "https://this-host-should-not-exist.invalid/air-quality"
        )

        fetch_city(23.03, 72.58, retries=3)

    finally:

        API_URL = original_url


if __name__ == "__main__":

    import sys

    if "--test-failures" in sys.argv:

        test_failures()

        print("Failure tests completed.")

    else:

        for round_number in range(ROUNDS):

            print(f"Round {round_number + 1}/{ROUNDS}")

            run_once()

            if round_number < ROUNDS - 1:
                time.sleep(INTERVAL_SECONDS)
```