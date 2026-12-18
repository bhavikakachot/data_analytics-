# Task 2: Food Delivery Record Cleaning

# Raw restaurant names
restaurants = [
    "  pizza palace ",
    "BURGER KING",
    "  dominos ",
    "  ",
    "12345",
    "SUBWAY ",
    "  cafe coffee day",
    " KFC ",
    "",
    "  taco bell  "
]

# Amount strings
amounts = [
    "Rs 150",
    "200.50",
    "Rs 300",
    "250",
    "Rs 175",
    "125.50",
    "Rs 400",
    "200"
]

clean_restaurants = []
skipped = 0

# Clean restaurant names
for name in restaurants:

    name = name.strip()

    if name == "" or name.isdigit():
        print("Skipped invalid entry:", name)
        skipped += 1

    else:
        name = name.replace("  ", " ")
        name = name.title()
        clean_restaurants.append(name)

# Display clean names
print("\nClean Restaurant Names:")

for name in clean_restaurants:
    print(name)

# Convert amounts into floats
total_amount = 0

for amount in amounts:

    amount = amount.replace("Rs", "").strip()
    amount = float(amount)

    total_amount += amount

# Final summary
print("\n========== FINAL SUMMARY ==========")
print("Total Valid Records:", len(clean_restaurants))
print("Total Skipped Records:", skipped)
print("Running Total Amount: Rs", round(total_amount, 2))