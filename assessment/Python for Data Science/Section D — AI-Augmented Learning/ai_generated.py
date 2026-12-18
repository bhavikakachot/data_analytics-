# # FOOD DELIVERY PLATFORM – MINI PROJECT

# ## STEP 1: BUILD WITH AI

# ### 1. Exact Prompt Given to AI

# Write a beginner-friendly Python program for a Food Delivery platform that:

# 1. Fetches the first 5 records from https://jsonplaceholder.typicode.com/posts?_limit=5 and prints each record's id and title.
# 2. Applies tiered commission to a hardcoded list of 6 order amounts using map() and lambda:
#    - 10% for orders up to Rs 200.
#    - 15% for orders from Rs 201 to Rs 500.
#    - 20% for orders above Rs 500.
# 3. Handles API failure by checking the HTTP status code before calling .json(). If the status code is not 200, print an error message and stop execution gracefully.
# 4. Saves the 5 fetched records to data/processed/records.json using json.dump() inside a with open() context manager with indent=2.
# 5. Include exception handling for network errors.

# ### 2. AI's Original Code

# import requests
# import json
# import os


# # Fetch Restaurants from API
# def fetch_restaurants():

#     url = "https://jsonplaceholder.typicode.com/posts?_limit=5"

#     response = requests.get(url)

#     if response.status_code == 200:

#         data = response.json()

#         for restaurant in data:
#             print("ID:", restaurant["id"])
#             print("Name:", restaurant["title"])

#         return data

#     else:
#         print("API Error:", response.status_code)
#         return None


# # Tiered Commission
# orders = [100, 200, 300, 450, 600, 800]

# commission = map(
#     lambda amount: amount * (
#         0.10 if amount <= 200 else
#         0.15 if amount <= 500 else
#         0.20
#     ),
#     orders
# )

# print("\nCommission Details:")

# for amount, result in zip(orders, commission):
#     print("Order Amount: Rs.", amount)
#     print("Commission: Rs.", result)


# # Save Records to JSON
# def save_records(data):

#     if data is None:
#         return

#     os.makedirs("data/processed", exist_ok=True)

#     with open("data/processed/records.json", "w") as file:

#         json.dump(data, file, indent=2)

#     print("\nRecords saved successfully!")


# # Main Program
# records = fetch_restaurants()

# if records is not None:

#     save_records(records)


# ## STEP 2: TEST & DEBUG (WITHOUT AI)

# ### 3. Corrected Python Code

# import requests
# import json
# import os
# import sys


# # Fetch Restaurants from API
# def fetch_restaurants():

#     url = "https://jsonplaceholder.typicode.com/posts?_limit=5"

#     try:

#         response = requests.get(url, timeout=10)

#         if response.status_code == 200:

#             data = response.json()

#             print("\n----- Restaurant Details -----")

#             for restaurant in data:

#                 print("ID:", restaurant["id"])
#                 print("Name:", restaurant["title"])

#             return data

#         else:

#             print("API Error! Status Code:", response.status_code)
#             print("Unable to fetch restaurant records.")

#             return None

#     except requests.RequestException as e:

#         print("Network Error:", e)

#         return None


# # Tiered Commission using map() and lambda
# orders = [100, 200, 300, 450, 600, 800]

# commission = map(
#     lambda amount: amount * (
#         0.10 if amount <= 200 else
#         0.15 if amount <= 500 else
#         0.20
#     ),
#     orders
# )


# # Calculate and Display Commission
# def calculate_commission():

#     print("\n----- Commission Details -----")

#     for amount, result in zip(orders, commission):

#         print("Order Amount: Rs.", amount)
#         print("Commission: Rs.", round(result, 2))
#         print("----------------------")


# # Save Records to JSON File
# def save_records(data):

#     os.makedirs("data/processed", exist_ok=True)

#     with open("data/processed/records.json", "w") as file:

#         json.dump(data, file, indent=2)

#     print("\nRecords saved successfully!")


# # Main Program
# def main():

#     records = fetch_restaurants()

#     if records is None:

#         print("\nProgram stopped due to API failure.")
#         sys.exit()

#     calculate_commission()

#     save_records(records)


# # Program Execution
# if __name__ == "__main__":

#     main()


# ### 4. Testing & Debugging Note

# The AI-generated code did not handle network connection errors, such as timeout or connection failure. It could crash if the API was unreachable. I improved the code by adding try-except with requests.RequestException and a timeout of 10 seconds. I also added graceful program termination using sys.exit() when the API fails.


# ## STEP 3: EXPECTED OUTPUT

# ----- Restaurant Details -----

# ID: 1
# Name: sunt aut facere repellat provident occaecati

# ID: 2
# Name: qui est esse

# ID: 3
# Name: ea molestias quasi exercitationem repellat qui ipsa sit aut

# ID: 4
# Name: eum et est occaecati

# ID: 5
# Name: nesciunt quas odio


# ----- Commission Details -----

# Order Amount: Rs. 100
# Commission: Rs. 10.0

# Order Amount: Rs. 200
# Commission: Rs. 20.0

# Order Amount: Rs. 300
# Commission: Rs. 45.0

# Order Amount: Rs. 450
# Commission: Rs. 67.5

# Order Amount: Rs. 600
# Commission: Rs. 120.0

# Order Amount: Rs. 800
# Commission: Rs. 160.0

# Records saved successfully!


# ## FINAL PROJECT STRUCTURE

# Food_Delivery/
# │
# ├── food_delivery.py
# │
# └── data/
#     └── processed/
#         └── records.json


# ## SUBMISSION ITEMS

# 1. Exact prompt given to AI.
# 2. AI's original code.
# 3. Corrected Python code.
# 4. Testing and Debugging Note.
# 5. Expected output and records.json file.