class Member:
    def __init__(self, name, age, plan):
        self.name = name
        self.__age = age
        self.plan = plan
        self.visits = []

        # Set fee according to membership plan
        prices = {
            "Monthly": 1200,
            "Quarterly": 3300,
            "Annual": 11000
        }

        self.__fee_due = prices[self.plan]

    # Pay membership fee
    def pay(self, amount):
        if amount <= 0:
            raise ValueError("Payment must be greater than 0")

        if amount > self.__fee_due:
            raise ValueError("Payment cannot exceed balance due")

        self.__fee_due -= amount

    # Return remaining balance
    def balance_due(self):
        return self.__fee_due


# Create Quarterly member
member = Member("Aarav", 25, "Quarterly")

# First payment
member.pay(1000)
print("Balance after first payment:", member.balance_due())

# Second payment
member.pay(2300)
print("Balance after second payment:", member.balance_due())


# Access private variable directly
try:
    print(member.__fee_due)

except AttributeError as e:
    print("AttributeError:", e)


# Access using name mangling
print("Private fee using name mangling:", member._Member__fee_due)