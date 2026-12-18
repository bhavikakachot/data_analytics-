# ```python
# import requests
# import json
# import os


# # 1. Order Class
# class Order:

#     def __init__(self, id, name, amount, status=True):
#         self.id = id
#         self.name = name
#         self.amount = amount
#         self.status = status

#     def to_dict(self):
#         return {
#             "id": self.id,
#             "name": self.name,
#             "amount": self.amount,
#             "status": self.status
#         }


# # Store records as class instances
# records = []


# # 2. Fetch Restaurants from API
# def fetch_restaurants():

#     url = "https://jsonplaceholder.typicode.com/posts?_limit=10"

#     try:
#         response = requests.get(url, timeout=10)

#         if response.status_code == 200:

#             data = response.json()

#             for item in data:

#                 restaurant = Order(
#                     item["id"],
#                     item["title"],
#                     0,
#                     True
#                 )

#                 records.append(restaurant)

#             print("\n10 Restaurants fetched successfully!")

#             display_records()

#         else:
#             print("API Error:", response.status_code)
#             print("Unable to fetch records.")

#     except requests.RequestException as e:
#         print("Network Error:", e)


# # 3. Display Records
# def display_records():

#     if not records:
#         print("\nNo records available.")
#         return

#     print("\n------ Restaurant Records ------")

#     for r in records:

#         print("ID:", r.id)
#         print("Name:", r.name)
#         print("Amount:", r.amount)
#         print("Status:", "Active" if r.status else "Inactive")
#         print("------------------------")


# # 4. Numeric Input Validation
# def get_number(message, number_type):

#     while True:

#         try:
#             return number_type(input(message))

#         except ValueError:
#             print("Invalid input! Please enter a valid number.")


# # 5. Add New Restaurant
# def add_restaurant():

#     print("\n------ Add New Restaurant ------")

#     id = get_number("Enter Restaurant ID: ", int)

#     amount = get_number("Enter Restaurant Amount: ", float)

#     name = input("Enter Restaurant Name: ")

#     while True:

#         status = input("Enter Status (yes/no): ").lower()

#         if status in ["yes", "no"]:
#             break

#         print("Please enter yes or no.")

#     restaurant = Order(
#         id,
#         name,
#         amount,
#         status == "yes"
#     )

#     records.append(restaurant)

#     print("\nRestaurant added successfully!")


# # 6. Calculate Commission using map() and filter()
# def calculate_commission():

#     if not records:
#         print("\nNo records available.")
#         return

#     commission_rate = 0.10

#     active_records = filter(
#         lambda r: r.status == True,
#         records
#     )

#     commissions = map(
#         lambda r: (r.name, r.amount, r.amount * commission_rate),
#         active_records
#     )

#     print("\n------ Restaurant Commission ------")

#     for name, amount, commission in commissions:

#         print("Restaurant:", name)
#         print("Amount:", amount)
#         print("Commission (10%):", commission)
#         print("------------------------")


# # 7. Save Records to JSON File
# def save_records():

#     os.makedirs("data/processed", exist_ok=True)

#     data = [r.to_dict() for r in records]

#     with open("data/processed/records.json", "w") as file:

#         json.dump(data, file, indent=4)

#     print("\nRecords saved successfully!")


# # 8. Load Records from JSON File
# def load_records():

#     global records

#     path = "data/processed/records.json"

#     if not os.path.exists(path):
#         print("\nFile not found! Save records first.")
#         return

#     try:

#         with open(path, "r") as file:

#             data = json.load(file)

#         records = [
#             Order(
#                 item["id"],
#                 item["name"],
#                 item["amount"],
#                 item["status"]
#             )
#             for item in data
#         ]

#         print("\nRecords loaded successfully!")

#         display_records()

#     except (json.JSONDecodeError, KeyError, TypeError) as e:
#         print("File loading error:", e)


# # 9. Main Menu
# def main():

#     while True:

#         print("\n================================")
#         print(" FOOD DELIVERY DATA PIPELINE")
#         print("================================")

#         print("1. Fetch and Display Restaurants")
#         print("2. Add New Restaurant")
#         print("3. Calculate Commission")
#         print("4. Save and Load Records")
#         print("5. Display All Records")
#         print("6. Exit")

#         choice = input("\nEnter your choice: ")

#         if choice == "1":

#             fetch_restaurants()

#         elif choice == "2":

#             add_restaurant()

#         elif choice == "3":

#             calculate_commission()

#         elif choice == "4":

#             save_records()
#             load_records()

#         elif choice == "5":

#             display_records()

#         elif choice == "6":

#             print("\nThank you for using Food Delivery Pipeline!")
#             break

#         else:

#             print("\nInvalid choice! Please try again.")


# # 10. Program Execution
# if __name__ == "__main__":

#     main()
# ```