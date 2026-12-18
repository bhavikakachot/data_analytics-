import urllib.request
import urllib.error
import json
import time

# Base API URL
BASE_URL = "https://jsonplaceholder.typicode.com"

# Four API endpoints
urls = [
    BASE_URL + "/posts?userId=2",
    BASE_URL + "/posts/1",
    BASE_URL + "/todos/5",
    BASE_URL + "/posts/9999"
]

# Store API call details
api_logs = []

# Make API calls
for url in urls:

    try:
        # Open API URL
        with urllib.request.urlopen(url) as response:

            # Get status code
            status = response.status

            # Get Content-Type header
            content_type = response.headers.get("Content-Type")

            # Read and decode response
            data = response.read().decode("utf-8")

            # Parse JSON data
            result = json.loads(data)

            # Count items
            if isinstance(result, list):
                item_count = len(result)
            else:
                item_count = 1

            # Store API details
            log = {
                "url": url,
                "status": status,
                "content_type": content_type,
                "item_count": item_count
            }

    except urllib.error.HTTPError as e:

        # Handle HTTP errors
        log = {
            "url": url,
            "status": e.code,
            "content_type": e.headers.get("Content-Type"),
            "item_count": 0
        }

    api_logs.append(log)

    print(log)

    # Pause for 1 second between calls
    if url != urls[-1]:
        time.sleep(1)


# Save API logs into JSON file
with open("api_call_log.json", "w") as file:
    json.dump(api_logs, file, indent=4)

print("\nAPI call log saved successfully!")