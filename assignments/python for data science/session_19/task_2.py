import json
from urllib.parse import urlencode

# Base API URL
BASE_URL = "https://api.bikes-example.in/v1"

# Authorization headers
headers = {
    "Content-Type": "application/json",
    "Authorization": "Bearer <token>"
}

# Create five API call dictionaries
calls = [

    # 1. List bikes
    {
        "name": "List Bikes",
        "method": "GET",
        "url": BASE_URL + "/bikes?" + urlencode({
            "city": "Surat",
            "max_price": 60000
        }),
        "headers": headers
    },

    # 2. Get one bike
    {
        "name": "Get One Bike",
        "method": "GET",
        "url": BASE_URL + "/bikes/101",
        "headers": headers
    },

    # 3. Add a listing
    {
        "name": "Add Listing",
        "method": "POST",
        "url": BASE_URL + "/bikes",
        "headers": headers,
        "body": {
            "brand": "Honda",
            "model": "Activa 6G",
            "year": 2022,
            "city": "Surat",
            "price": 55000
        }
    },

    # 4. Change a price
    {
        "name": "Change Price",
        "method": "PUT",
        "url": BASE_URL + "/bikes/101",
        "headers": headers,
        "body": {
            "price": 52000
        }
    },

    # 5. Delete a listing
    {
        "name": "Delete Listing",
        "method": "DELETE",
        "url": BASE_URL + "/bikes/101",
        "headers": headers
    }
]


# Print METHOD and URL
for call in calls:
    print(call["method"], call["url"])


# Save API plan as JSON file
with open("bike_api_plan.json", "w") as file:
    json.dump(calls, file, indent=4)

print("\nAPI plan saved successfully!")