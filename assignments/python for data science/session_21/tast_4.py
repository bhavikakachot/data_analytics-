import requests
import csv
import json

# 1. Fetch posts from API
url = "https://jsonplaceholder.typicode.com/posts"

response = requests.get(url)

if response.status_code == 200:

    posts = response.json()

    # 2. Count posts per userId
    post_counts = {}

    for post in posts:

        uid = post['userId']

        post_counts[uid] = post_counts.get(uid, 0) + 1

    print("Total Posts:", len(posts))


    # 3. Merge post counts into user rows
    user_post_data = []

    for user in flat_users:

        uid = user['id']

        record = {
            'id': user['id'],
            'name': user['name'],
            'city': user['city'],
            'post_count': post_counts.get(uid, 0)
        }

        user_post_data.append(record)


    # 4. Save data into CSV
    filename = "user_post_counts.csv"

    fieldnames = ['id', 'name', 'city', 'post_count']

    with open(filename, 'w', newline='', encoding='utf-8') as file:

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()

        writer.writerows(user_post_data)

    print("CSV file saved successfully!")


    # 5. Save data into JSON
    with open("user_post_counts.json", "w", encoding='utf-8') as file:

        json.dump(user_post_data, file, indent=4)

    print("JSON file saved successfully!")


    # 6. Check total post count
    total_count = sum(user['post_count'] for user in user_post_data)

    print("\nPost Count Verification:")
    print("Total Post Count:", total_count)

    if total_count == 100:
        print("Verification Successful!")
    else:
        print("Verification Failed!")

else:
    print("Error:", response.status_code)