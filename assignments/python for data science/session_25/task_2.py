import pandas as pd

# Load city-wise summary
df = pd.read_csv("aqi_tracker.csv")

# Sort by average PM2.5 (highest to lowest)
df = df.sort_values(
    by="avg_pm25",
    ascending=False,
    na_position="last"
).reset_index(drop=True)

# Assign rank from 1 to 10
df["rank"] = range(1, len(df) + 1)

# Function to assign PM2.5 band
def get_band(value):
    if pd.isna(value):
        return None
    elif value <= 30:
        return "Good"
    elif value <= 60:
        return "Satisfactory"
    elif value <= 90:
        return "Moderate"
    elif value <= 120:
        return "Poor"
    else:
        return "Very poor"

df["band"] = df["avg_pm25"].apply(get_band)

# Select required columns
ranking = df[["rank", "city", "avg_pm25", "band"]]

# Save ranking CSV
ranking.to_csv("aqi_ranking.csv", index=False)

# Display complete ranking
print("--- CityAir Tracker: City Ranking ---")
print(ranking.to_string(index=False))

# Print top 3 cities
print("\n--- Top 3 Cities by Average PM2.5 ---")
print(ranking.head(3).to_string(index=False))

print("\nTotal cities ranked:", len(ranking))
print("File saved successfully: aqi_ranking.csv")