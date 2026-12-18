import requests

# API URL
url = "https://jsonplaceholder.typicode.com/todos"

# Send GET request
response = requests.get(url)

# Print status code
print("Status Code:", response.status_code)

# Check response status
if response.status_code == 200:

    # Convert response into Python data
    todos = response.json()

    # Print data type and length
    print("Data Type:", type(todos))
    print("Total Todos:", len(todos))

    # Print first three todo titles
    print("\nFirst Three Todo Titles:")

    for todo in todos[:3]:
        print(todo["title"])

else:
    # Print error response
    print("Error:", response.text)