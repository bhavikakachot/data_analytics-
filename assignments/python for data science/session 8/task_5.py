prices = [500, 0, 300, 700, 800, 200, 400]

total = 0

for price in prices:
    if price == 0:
        continue

    total += price

    if total > 2000:
        total -= price
        break

print("Final Total: ₹", total)