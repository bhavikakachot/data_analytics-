import requests
import json

url = "https://httpbin.org/post"

payload = {
    'student': 'Bhavika',
    'course': 'data_science'
}


# 1. POST request using data=
response1 = requests.post(url, data=payload)

result1 = response1.json()

print("----- Using data= -----")
print("Form:", result1['form'])
print("JSON:", result1['json'])
print("Content-Type:", result1['headers']['Content-Type'])


# 2. POST request using json=
response2 = requests.post(url, json=payload)

result2 = response2.json()

print("\n----- Using json= -----")
print("Form:", result2['form'])
print("JSON:", result2['json'])
print("Content-Type:", result2['headers']['Content-Type'])


# 3. Save both results in JSON file
with open("post_compare.json", "w") as file:
    json.dump({
        "data_request": result1,
        "json_request": result2
    }, file, indent=4)

print("\nResults saved successfully in post_compare.json")