import requests
import csv

# API URL
url = "https://api.open-meteo.com/v1/forecast"

# Gujarat cities with latitude and longitude
cities = {
    'Ahmedabad': (23.03, 72.58),
    'Surat': (21.17, 72.83),
    'Rajkot': (22.30, 70.80),
    'Bhuj': (23.25, 69.67),
    'Vadodara': (22.31, 73.18)
}

# Required parameters
params = {
    'daily': 'temperature_2m_max,temperature_2m_min,precipitation_sum',
    'forecast_days': 7,
    'timezone': 'Asia/Kolkata'
}

# Store all weather records
weather_data = []

# Fetch weather for each city
for city, coordinates in cities.items():

    latitude, longitude = coordinates

    params['latitude'] = latitude
    params['longitude'] = longitude

    response = requests.get(url, params=params, timeout=10)

    if response.status_code == 200:

        data = response.json()

        daily = data['daily']

        # Extract daily weather information
        for i in range(len(daily['time'])):

            record = {
                'city': city,
                'date': daily['time'][i],
                'temp_max_c': daily['temperature_2m_max'][i],
                'temp_min_c': daily['temperature_2m_min'][i],
                'rain_mm': daily['precipitation_sum'][i]
            }

            weather_data.append(record)

        print(f"{city}: Weather fetched successfully")

    else:
        print(f"{city}: Error {response.status_code}")


# Save data into CSV
filename = 'gujarat_forecast.csv'

fieldnames = [
    'city',
    'date',
    'temp_max_c',
    'temp_min_c',
    'rain_mm'
]

with open(filename, 'w', newline='', encoding='utf-8') as file:

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()

    writer.writerows(weather_data)


# Verify CSV data
print("\nWeather Data Saved Successfully!")

print("Total Records:", len(weather_data))
print("Expected Records:", 35)

if len(weather_data) == 35:
    print("Verification Successful!")
else:
    print("Verification Failed!")