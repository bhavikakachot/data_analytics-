class Member:
    def __init__(self, name, age, plan):
        self.name = name
        self.age = age
        self.plan = plan
        self.visits = []

    # Add gym visit date
    def check_in(self, date_text):
        self.visits.append(date_text)

    # Count total visits
    def visit_count(self):
        return len(self.visits)

    # Return plan price
    def plan_price(self):
        if self.plan == "Monthly":
            return 1200
        elif self.plan == "Quarterly":
            return 3300
        elif self.plan == "Annual":
            return 11000


# Create five members
member1 = Member("Aarav", 24, "Monthly")
member2 = Member("Diya", 29, "Quarterly")
member3 = Member("Rohan", 35, "Annual")
member4 = Member("Meera", 22, "Monthly")
member5 = Member("Kabir", 41, "Annual")


# Check-in for first member
member1.check_in("2026-03-01")
member1.check_in("2026-03-03")
member1.check_in("2026-03-05")

# Check-in for second member
member2.check_in("2026-03-02")
member2.check_in("2026-03-04")


# Store all members in a list
members = [member1, member2, member3, member4, member5]


# Print visit count and plan price
for member in members:
    print("Name:", member.name)
    print("Visit Count:", member.visit_count())
    print("Plan Price:", member.plan_price())
    print()