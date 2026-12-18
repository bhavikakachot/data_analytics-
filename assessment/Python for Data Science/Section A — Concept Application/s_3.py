from functools import reduce

# Step 1: Create delivery order records
orders = [
    {"order_id": 101, "amount": 500},
    {"order_id": 102, "amount": 800},
    {"order_id": 103, "amount": 1200},
    {"order_id": 104, "amount": 300},
    {"order_id": 105, "amount": 1500}
]

# Step 2: Create a named function
def calculate_commission(amount):
    return amount * 0.10

# Step 3: Apply commission using map() and lambda
commissions = list(map(lambda order: calculate_commission(order["amount"]), orders))

print("Commission for each order:")
print(commissions)

# Step 4: Filter commissions above 100
high_commissions = list(filter(lambda x: x > 100, commissions))

print("\nCommissions above 100:")
print(high_commissions)

# Step 5: Calculate total using reduce()
total_commission = reduce(lambda x, y: x + y, commissions)

print("\nTotal Commission:")
print(total_commission)