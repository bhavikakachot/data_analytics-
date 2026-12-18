from datetime import datetime, timedelta


class Member:
    def __init__(self, name, plan):
        self.name = name
        self.plan = plan


class GymDesk:

    # Private method: Calculate membership amount
    def __calculate_amount(self, member, months):
        amount = 1200 * months

        if member.plan == "Monthly" and months >= 6:
            amount = amount * 0.90

        return int(amount)

    # Private method: Calculate valid till date
    def __calculate_valid_till(self, months):
        start_date = datetime.strptime("2026-04-01", "%Y-%m-%d")

        valid_date = start_date + timedelta(days=30 * months)

        return valid_date.strftime("%Y-%m-%d")

    # Public method
    def renew_membership(self, member, months):
        amount = self.__calculate_amount(member, months)
        valid_till = self.__calculate_valid_till(months)

        receipt = {
            "Member": member.name,
            "Plan": member.plan,
            "Months": months,
            "Amount": amount,
            "Valid Till": valid_till
        }

        return receipt


# Create Monthly member
member = Member("Aarav", "Monthly")

# Create GymDesk object
desk = GymDesk()

# Print receipts for 1, 3 and 6 months
receipt1 = desk.renew_membership(member, 1)
receipt2 = desk.renew_membership(member, 3)
receipt3 = desk.renew_membership(member, 6)

print(receipt1)
print(receipt2)
print(receipt3)