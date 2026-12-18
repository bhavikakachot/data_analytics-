from functools import reduce

# Restaurant records
records = [
    {"id": 1, "name": "Pizza Palace", "amount": 500},
    {"id": 2, "name": "Burger King", "amount": 800},
    {"id": 3, "name": "Dominos", "amount": 1200},
    {"id": 4, "name": "Subway", "amount": 300},
    {"id": 5, "name": "KFC", "amount": 1500},
    {"id": 6, "name": "Taco Bell", "amount": 700}
]

# Calculate commission using three tiers
def calculate_fee(amount):

    if amount <= 500:
        return amount * 0.05

    elif amount <= 1000:
        return amount * 0.10

    else:
        return amount * 0.15


# Calculate fees using map() and lambda
fee_records = list(
    map(
        lambda r: {
            **r,
            "fee": calculate_fee(r["amount"])
        },
        records
    )
)

print("Restaurant Fee Details:")

for record in fee_records:
    print(record)


# Filter fees above 50
audit_records = list(
    filter(lambda r: r["fee"] > 50, fee_records)
)

print("\nAudit Records (Fee Above 50):")

for record in audit_records:
    print(record)


# Calculate total fee using reduce()
total_fee = reduce(
    lambda x, y: x + y["fee"],
    fee_records,
    0
)

print("\nTotal Fee:", round(total_fee, 2))