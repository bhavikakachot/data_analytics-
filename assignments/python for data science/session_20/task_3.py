import requests

url = "https://jsonplaceholder.typicode.com/todos"

# Three POST requests
for i in range(1, 4):

    data = {
        'userId': 11,
        'title': f'My new todo {i}',
        'completed': 'false'
    }

    response = requests.post(url, data=data)

    print("Status Code:", response.status_code)
    print("Todo ID:", response.json()['id'])
    print("-" * 30)


# GET request to check saved todo
get_response = requests.get(url + "/201")

print("GET Status Code:", get_response.status_code)