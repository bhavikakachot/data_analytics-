import requests
import json

# API URLs
geo_url = "https://geocoding-api.open-meteo.com/v1/search"
weather_url = "https://api.open-meteo.com/v1/forecast"

# Cities
cities = ['Gandhinagar', 'Anand', 'Mehsana']

# Store final results
outdoor_days = []

for city in cities:

    # 1. Geocoding API
    geo_params = {
        'name': city,
        'count': 1
    }

    geo_response = requests.get(
        geo_url,
        params=geo_params,
        timeout=10
    )

    if geo_response.status_code != 200:
        print(f"{city}: Geocoding API error")
        continue

    geo_data = geo_response.json()

    # Check geocoding results
    if not geo_data.get('results'):
        print(f"{city}: Location not found")
        continue

    location = geo_data['results'][0]

    latitude = location['latitude']
    longitude = location['longitude']

    print(f"\n{city}: {latitude}, {longitude}")

    # 2. Forecast API
    weather_params = {
        'latitude': latitude,
        'longitude': longitude,
        'daily': 'temperature_2m_max,temperature_2m_min,precipitation_sum',
        'forecast_days': 7,
        'timezone': 'Asia/Kolkata'
    }

    weather_response = requests.get(
        weather_url,
        params=weather_params,
        timeout=10
    )

    if weather_response.status_code != 200:
        print(f"{city}: Weather API error")
        continue

    weather_data = weather_response.json()

    daily = weather_data['daily']

    # 3. Find eligible outdoor days
    eligible_days = []

    for i in range(len(daily['time'])):

        temp_max = daily['temperature_2m_max'][i]
        rain = daily['precipitation_sum'][i]

        if temp_max is not None and rain is not None:

            if temp_max <= 36:

                eligible_days.append({
                    'date': daily['time'][i],
                    'temp_max_c': temp_max,
                    'temp_min_c': daily['temperature_2m_min'][i],
                    'rain_mm': rain
                })

    # 4. Select day with lowest rainfall
    if eligible_days:

        best_day = min(
            eligible_days,
            key=lambda x: x['rain_mm']
        )

        result = {
            'city': city,
            'best_outdoor_day': best_day
        }

    else:

        result = {
            'city': city,
            'best_outdoor_day': None
        }

    outdoor_days.append(result)

    print("Best Outdoor Day:", result['best_outdoor_day'])


# 5. Save results into JSON
with open('outdoor_days.json', 'w', encoding='utf-8') as file:

    json.dump(outdoor_days, file, indent=4)

print("\nOutdoor Days Saved Successfully!")