import pandas as pd

summary = []

for city, values in aqi_data.items():

    first_pm25 = values[0]
    last_pm25 = values[23]

    # Calculate percentage change
    if first_pm25 is not None and first_pm25 != 0 and last_pm25 is not None:
        change_pct = round((last_pm25 - first_pm25) / first_pm25 * 100, 2)
    else:
        change_pct = None

    # Ignore None values
    valid_values = [value for value in values if value is not None]

    if valid_values:
        high_pm25 = max(valid_values)
        low_pm25 = min(valid_values)
        avg_pm25 = round(sum(valid_values) / len(valid_values), 2)
    else:
        high_pm25 = None
        low_pm25 = None
        avg_pm25 = None

    summary.append({
        "city": city,
        "first_pm25": first_pm25,
        "last_pm25": last_pm25,
        "change_pct": change_pct,
        "high_pm25": high_pm25,
        "low_pm25": low_pm25,
        "avg_pm25": avg_pm25
    })

# Create DataFrame
df = pd.DataFrame(summary)

# Save CSV file
df.to_csv("aqi_tracker.csv", index=False)

# Display results
print(df)

print("\nCSV file saved successfully: aqi_tracker.csv")
print("Total rows:", len(df))
print("Total columns:", len(df.columns))