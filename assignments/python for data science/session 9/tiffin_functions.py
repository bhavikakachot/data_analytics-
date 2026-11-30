def weekly_summary(days):
    """Return the total number of meals ordered during the week."""
    return sum(days)


def delivery_charge(distance):
    """Calculate delivery fees at 6 currency units per kilometer."""
    return distance * 6


def tiffin_report(days, orders, price=80, discount_rate=0.0):
    revenue = weekly_summary(days) * price * (1 - discount_rate)
    total_delivery_fees = orders * delivery_charge(5)

    print(f"Revenue after discount: {revenue}")
    print(f"Total delivery fees: {total_delivery_fees}")


if __name__ == "__main__":
    weekly_orders = [57, 57, 57, 57, 57]
    total_orders = 361

    tiffin_report(weekly_orders, total_orders)
    tiffin_report(weekly_orders, total_orders, discount_rate=0.1)
