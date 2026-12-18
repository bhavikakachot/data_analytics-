import requests
import json

base_url = "https://httpbin.org"

api_key = "my_secret_api_key"

report = []


# 1. API Key using Header
response1 = requests.get(
    base_url + "/headers",
    headers={'X-API-Key': api_key}
)

data1 = response1.json()

report.append({
    'call': 'API Key Header',
    'status': response1.status_code,
    'result': f"API Key received: {data1['headers'].get('X-Api-Key')}"
})


# 2. API Key using Query Parameter
response2 = requests.get(
    base_url + "/get",
    params={'api_key': api_key}
)

data2 = response2.json()

report.append({
    'call': 'API Key Query Parameter',
    'status': response2.status_code,
    'result': f"API Key received: {data2['args'].get('api_key')}"
})


# 3. Bearer Token Authentication
response3 = requests.get(
    base_url + "/bearer",
    headers={'Authorization': 'Bearer test_token_123'}
)

data3 = response3.json()

report.append({
    'call': 'Bearer Token',
    'status': response3.status_code,
    'result': f"Authenticated: {data3.get('authenticated')}"
})


# 4. Basic Authentication
response4 = requests.get(
    base_url + "/basic-auth/student/pass123",
    auth=('student', 'pass123')
)

data4 = response4.json()

report.append({
    'call': 'Basic Authentication',
    'status': response4.status_code,
    'result': f"Authenticated: {data4.get('authenticated')}"
})


# 5. Bearer Token without Header
response5 = requests.get(
    base_url + "/bearer"
)

report.append({
    'call': 'Bearer Token Without Header',
    'status': response5.status_code,
    'result': 'Authentication failed: Authorization header missing'
})


# Save report into JSON file
with open('auth_report.json', 'w', encoding='utf-8') as file:

    json.dump(report, file, indent=4)

print("Authentication Report Saved Successfully!")

# Print report
for item in report:
    print(item)