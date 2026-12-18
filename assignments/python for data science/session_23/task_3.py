```python
import csv
import requests

FORECAST_URL = "https://api.open-meteo.com/v1/forecast"


# Fetch weather forecast
def fetch_forecast(lat, lon):
    try:
        response = requests.get(
            FORECAST_URL,
            params={
                "latitude": lat,
                "longitude": lon,
                "daily": "temperature_2m_max,precipitation_sum",
                "forecast_days": 7,
                "timezone": "auto"
            },
            timeout=10
        )

        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException as e:
        print("Weather API request failed:", e)
        return None


# Read CSV and analyze weather
def weather_summary():
    with open("gujarat_forecast.csv", "r", newline="") as file:
        reader = csv.DictReader(file)

        hottest = None
        rain_by_city = {}

        for row in reader:
            city = row["city"]
            date = row["date"]
            temp = float(row["temp_max_c"])
            rain = float(row["rain_mm"])

            # Find hottest city-day
            if hottest is None or temp > hottest["temp"]:
                hottest = {
                    "city": city,
                    "date": date,
                    "temp": temp
                }

            # Calculate total rainfall city-wise
            rain_by_city[city] = rain_by_city.get(city, 0) + rain

    # Print hottest city-day
    print("\n--- Weather Brief ---")

    if hottest:
        print(
            f"Hottest city-day: {hottest['city']} "
            f"on {hottest['date']} "
            f"({hottest['temp']}°C)"
        )

    # Find city with maximum rainfall
    if rain_by_city:
        rainiest_city = max(rain_by_city, key=rain_by_city.get)

        print(
            f"City with most total rain: {rainiest_city} "
            f"({rain_by_city[rainiest_city]} mm)"
        )


# Test API calls
if __name__ == "__main__":

    # Test 1: Valid API call for Bhuj
    print("--- Testing Bhuj API ---")

    bhuj = fetch_forecast(23.2419, 69.6669)

    if bhuj is not None:
        print("Bhuj forecast fetched successfully!")

    # Test 2: Unreachable host
    print("\n--- Testing Unreachable Host ---")

    original_url = FORECAST_URL
    FORECAST_URL = "https://unreachable-host.invalid/forecast"

    failed = fetch_forecast(23.2419, 69.6669)

    if failed is None:
        print("Failed request handled successfully!")

    FORECAST_URL = original_url

    # Read CSV and print summary
    print()
    weather_summary()
```