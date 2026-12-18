import json
import statistics
from datetime import datetime

from autofare_utils import night_fare


trips = [
    ("2026-03-14 23:10", 6.2),
    ("2026-03-15 13:00", 1.2),
    ("2026-03-15 04:45", 2.8),
    ("2026-03-15 08:30", 3.5),
    ("2026-03-15 22:15", 10.0),
]

trip_results = []
fares = []
for start_text, distance_km in trips:
    start_time = datetime.strptime(start_text, "%Y-%m-%d %H:%M")
    fare = night_fare(distance_km, start_time.hour)
    fares.append(fare)
    trip_results.append(
        {
            "start_time": start_text,
            "distance_km": distance_km,
            "fare": fare,
        }
    )
    print(f"{start_text}: Rs {fare}")

print(f"Mean fare: Rs {statistics.mean(fares)}")
print(f"Median fare: Rs {statistics.median(fares)}")

with open("autofare_trips.json", "w", encoding="utf-8") as trips_file:
    json.dump(trip_results, trips_file, indent=2)
