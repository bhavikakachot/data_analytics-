import requests

# Create a session
session = requests.Session()

# Set custom header
session.headers.update({
    'X-Student': 'Bhavika'
})

# 1. Set cookie
response1 = session.get(
    'https://httpbin.org/cookies/set?course=data_science'
)

print("Cookie Set Status:", response1.status_code)


# 2. Get headers using same session
response2 = session.get('https://httpbin.org/headers')

print("\n----- Headers -----")
headers = response2.json()['headers']

print(headers)


# 3. Get cookies using same session
response3 = session.get('https://httpbin.org/cookies')

print("\n----- Cookies -----")
cookies = response3.json()['cookies']

print(cookies)


# 4. Close session
session.close()