import json
import os


# Create Order class
class Order:

    def __init__(self, order_id, restaurant_name,
                 amount, delivery_time_minutes, is_delivered):

        self.order_id = order_id
        self.restaurant_name = restaurant_name
        self.amount = amount
        self.delivery_time_minutes = delivery_time_minutes
        self.is_delivered = is_delivered

    # Convert object into dictionary
    def to_dict(self):

        return {
            "order_id": self.order_id,
            "restaurant_name": self.restaurant_name,
            "amount": self.amount,
            "delivery_time_minutes": self.delivery_time_minutes,
            "is_delivered": self.is_delivered
        }

    # Convert dictionary into object
    @classmethod
    def from_dict(cls, data):

        return cls(
            data["order_id"],
            data["restaurant_name"],
            data["amount"],
            data["delivery_time_minutes"],
            data["is_delivered"]
        )


# Create order records
orders = [
    Order(101, "Pizza Palace", 500, 30, True),
    Order(102, "Burger King", 800, 40, True),
    Order(103, "Dominos", 1200, 35, False),
    Order(104, "KFC", 600, 25, True)
]


# Save records to JSON file
def save_records(records, filepath):

    try:

        os.makedirs(os.path.dirname(filepath), exist_ok=True)

        with open(filepath, "w") as file:

            json.dump(
                [record.to_dict() for record in records],
                file,
                indent=4
            )

        print("Records saved successfully.")

    except Exception as e:

        print("Error while saving:", e)

    finally:

        print("Operation complete")


# Load records from JSON file
def load_records(filepath):

    try:

        with open(filepath, "r") as file:

            data = json.load(file)

        records = [Order.from_dict(item) for item in data]

        print("Records loaded successfully.")

        return records

    except FileNotFoundError:

        print("File not found.")
        return []

    except Exception as e:

        print("Error while loading:", e)
        return []

    finally:

        print("Operation complete")


# File path
filepath = "data/processed/records.json"

# Save records
save_records(orders, filepath)

# Load records
loaded_orders = load_records(filepath)

# Display loaded records
print("\nLoaded Order Records:")

for order in loaded_orders:
    print(order.to_dict())

print("\nTotal Loaded Records:", len(loaded_orders))