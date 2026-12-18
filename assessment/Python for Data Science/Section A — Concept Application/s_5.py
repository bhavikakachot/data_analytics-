import requests

url = "https://jsonplaceholder.typicode.com/posts/1"

try:
    response = requests.get(url, timeout=10)

    if response.status_code == 200:
        print("Success: Request completed.")

    elif response.status_code == 401:
        print("Unauthorized: Check API key.")

    elif response.status_code == 429:
        print("Too many requests: Wait and retry.")

    elif response.status_code == 500:
        print("Server error: Retry later.")

    else:
        print("Unexpected status:", response.status_code)

except requests.exceptions.RequestException as e:
    print("API Error:", e)

finally:
    try:
        with open("payment_output.txt", "w") as file:
            file.write("Payment API testing completed.")

        print("File written successfully.")

    except OSError as e:
        print("File Error:", e)