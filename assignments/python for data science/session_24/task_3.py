import json
import pandas as pd

# 1. Save raw hourly readings to JSON
with open("aqi_hourly_raw.json", "w") as file:
    json.dump(aqi_data, file, indent=4)

print("Raw hourly data saved successfully!")


# 2. Read CSV file
csv_data = pd.read_csv("aqi_tracker.csv")

print("\n--- CSV Verification ---")
print("Total rows:", len(csv_data))
print("Total columns:", len(csv_data.columns))

print("CSV has 10 rows:", len(csv_data) == 10)
print("CSV has 7 columns:", len(csv_data.columns) == 7)


# 3. Read JSON file
with open("aqi_hourly_raw.json", "r") as file:
    json_data = json.load(file)

print("\n--- JSON Verification ---")
print("Total cities:", len(json_data))

for city, values in json_data.items():
    print(f"{city}: {len(values)} readings - {len(values) == 24}")


# 4. Sort cities by average PM2.5
sorted_data = csv_data.sort_values(
    by="avg_pm25",
    ascending=False,
    na_position="last"
)

print("\n--- CityAir Tracker: Highest to Lowest Average PM2.5 ---")
print(sorted_data.to_string(index=False))