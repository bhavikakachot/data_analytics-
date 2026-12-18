import requests

url = "https://jsonplaceholder.typicode.com/todos"

print(f"{'UserId':<10}{'Total':<10}{'Completed':<15}{'Completion %'}")
print("-" * 50)

for uid in range(1, 11):

    params = {'userId': uid}

    response = requests.get(url, params=params)

    if response.status_code == 200:

        todos = response.json()

        total = len(todos)

        completed = sum(todo['completed'] for todo in todos)

        percentage = (completed / total) * 100

        print(f"{uid:<10}{total:<10}{completed:<15}{percentage:.1f}%")

        if uid == 1:
            print("\nRequest URL:", response.url)

    else:
        print("Error:", response.status_code)