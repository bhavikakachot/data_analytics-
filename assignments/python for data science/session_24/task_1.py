import requests

API_URL = "https://air-quality-api.open-meteo.com/v1/air-quality"

cities = {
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

aqi_data = {}

for city, (latitude, longitude) in cities.items():

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "hourly": "pm2_5",
        "forecast_days": 1,
        "timezone": "Asia/Kolkata"
    }

    try:
        response = requests.get(API_URL, params=params, timeout=10)
        response.raise_for_status()

        data = response.json()

        values = data.get("hourly", {}).get("pm2_5", [])

        # Store exactly 24 hourly values
        values = (values + [None] * 24)[:24]

        aqi_data[city] = values

        print(f"{city}: Data fetched successfully")

    except requests.exceptions.RequestException as e:
        print(f"{city}: Error - {e}")
        aqi_data[city] = [None] * 24


# Display all city data
print("\n--- CityAir Tracker: PM2.5 Report ---")

for city, values in aqi_data.items():
    print(f"\n{city}:")
    print(values)
    print("Total readings:", len(values))


# Verify total cities
print("\nTotal cities:", len(aqi_data))