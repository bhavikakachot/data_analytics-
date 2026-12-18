import requests

url = "https://jsonplaceholder.typicode.com/users"

response = requests.get(url)

if response.status_code == 200:

    users = response.json()

    # Convert nested JSON into flat dictionaries
    flat_users = []

    for user in users:

        flat_user = {
            'id': user['id'],
            'name': user['name'],
            'username': user['username'],
            'email': user['email'],
            'city': user['address']['city'],
            'lat': float(user['address']['geo']['lat']),
            'company': user['company']['name']
        }

        flat_users.append(flat_user)

    # Print all 10 flat dictionaries
    print("Total Users:", len(flat_users))

    for user in flat_users:
        print(user)

    # Sort users by latitude (largest first)
    top_users = sorted(
        flat_users,
        key=lambda x: x['lat'],
        reverse=True
    )

    # Print top 3 users
    print("\nTop 3 Users with Largest Latitude:")

    for user in top_users[:3]:
        print(user)

else:
    print("Error:", response.status_code)