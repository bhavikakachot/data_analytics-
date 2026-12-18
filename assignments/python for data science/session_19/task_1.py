import urllib.request
import json

# API URL
url = "https://jsonplaceholder.typicode.com/users/3"

# Open API URL
with urllib.request.urlopen(url) as response:

    # Read bytes and decode into string
    data = response.read().decode("utf-8")

    # Convert JSON string into Python dictionary
    user = json.loads(data)


# Print top-level keys
print("Top-level Keys:")
print(user.keys())


# Print user details
print("\nUser Details")

print("Name:", user["name"])
print("Email:", user["email"])

# Access nested address key
print("City:", user["address"]["city"])

# Access nested company key
print("Company:", user["company"]["name"])