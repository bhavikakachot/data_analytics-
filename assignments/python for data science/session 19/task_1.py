class Member:
    def __init__(self, name, age, plan):
        self.name = name
        self.age = age
        self.plan = plan
        self.visits = []


# Create five members of FitZone Fitness Club
member1 = Member("Aarav", 24, "Monthly")
member2 = Member("Diya", 29, "Quarterly")
member3 = Member("Rohan", 35, "Annual")
member4 = Member("Meera", 22, "Monthly")
member5 = Member("Kabir", 41, "Annual")


# Print each member's details using attribute access
members = [member1, member2, member3, member4, member5]

for member in members:
    print("Name:", member.name)
    print("Age:", member.age)
    print("Plan:", member.plan)
    print()

