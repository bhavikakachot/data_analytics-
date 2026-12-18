import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def get_json(path, params=None):

    url = BASE_URL + path

    response = requests.get(url, params=params, timeout=10)

    if response.status_code == 200:
        return response.json()

    else:
        raise RuntimeError(f"Request failed with status code: {response.status_code}")


# Test 1: Valid API request
try:
    data = get_json("/todos/1")
    print("Todo 1:", data)

except RuntimeError as e:
    print("Error:", e)


# Test 2: Invalid API request
try:
    data = get_json("/todos/9999")
    print("Todo 9999:", data)

except RuntimeError as e:
    print("Error:", e)