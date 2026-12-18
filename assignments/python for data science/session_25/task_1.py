import json
import os
import requests
import pandas as pd
import statistics

# File names
RAW_FILE = "aqi_hourly_raw.json"
CSV_FILE = "aqi_tracker.csv"
INSIGHTS_FILE = "aqi_insights.json"

# 1. Check whether previous session files exist
if os.path.exists(RAW_FILE) and os.path.exists(CSV_FILE):

    with open(RAW_FILE, "r") as file:
        aqi_data = json.load(file)

    df = pd.read_csv(CSV_FILE)

    print("Previous session data loaded successfully!")

else:
    # Fetch data for 5 cities if previous files are missing
    print("Previous files not found. Fetching new data...")

    API_URL = "https://air-quality-api.open-meteo.com/v1/air-quality"

    cities = {
        "Ahmedabad": (23.03, 72.58),
        "Surat": (21.17, 72.83),
        "Vadodara": (22.31, 73.18),
        "Rajkot": (22.30, 70.80),
        "Mumbai": (19.08, 72.88)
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

            aqi_data[city] = (values + [None] * 24)[:24]

        except requests.exceptions.RequestException as e:
            print(f"{city} error: {e}")
            aqi_data[city] = [None] * 24

    # Save raw JSON
    with open(RAW_FILE, "w") as file:
        json.dump(aqi_data, file, indent=4)

    # Create CSV summary
    summary = []

    for city, values in aqi_data.items():

        valid_values = [v for v in values if v is not None]

        first_pm25 = values[0]
        last_pm25 = values[23]

        if first_pm25 is not None and first_pm25 != 0 and last_pm25 is not None:
            change_pct = round(
                (last_pm25 - first_pm25) / first_pm25 * 100, 2
            )
        else:
            change_pct = None

        summary.append({
            "city": city,
            "first_pm25": first_pm25,
            "last_pm25": last_pm25,
            "change_pct": change_pct,
            "high_pm25": max(valid_values) if valid_values else None,
            "low_pm25": min(valid_values) if valid_values else None,
            "avg_pm25": round(sum(valid_values) / len(valid_values), 2)
            if valid_values else None
        })

    df = pd.DataFrame(summary)
    df.to_csv(CSV_FILE, index=False)


# 2. Find the most volatile city using population standard deviation
volatility = {}

for city, values in aqi_data.items():

    valid_values = [v for v in values if v is not None]

    if valid_values:
        volatility[city] = statistics.pstdev(valid_values)

if volatility:
    most_volatile_city = max(volatility, key=volatility.get)
    highest_volatility = round(volatility[most_volatile_city], 2)
else:
    most_volatile_city = None
    highest_volatility = None


# 3. Find cities whose average is below the overall mean
overall_mean = df["avg_pm25"].mean()

below_mean_cities = df[
    df["avg_pm25"] < overall_mean
]["city"].tolist()


# 4. Count hourly readings above 60 across all cities
readings_above_60 = sum(
    1
    for values in aqi_data.values()
    for value in values
    if value is not None and value > 60
)


# 5. Store all insights in a dictionary
insights = {
    "most_volatile_city": most_volatile_city,
    "highest_volatility": highest_volatility,
    "below_mean_cities": below_mean_cities,
    "overall_mean_avg_pm25": round(overall_mean, 2),
    "readings_above_60": readings_above_60
}


# 6. Save insights to JSON
with open(INSIGHTS_FILE, "w") as file:
    json.dump(insights, file, indent=4)


# 7. Display results
print("\n--- CityAir Tracker Insights ---")

print("Most volatile city:", most_volatile_city)
print("Highest volatility:", highest_volatility)

print("\nCities below overall average:")
print(below_mean_cities)

print("\nOverall mean PM2.5:", round(overall_mean, 2))

print("\nHourly readings above 60:", readings_above_60)

print("\nInsights saved successfully:", INSIGHTS_FILE)