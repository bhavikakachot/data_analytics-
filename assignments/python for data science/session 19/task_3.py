class Member:
    def __init__(self, name, age, plan):
        self.name = name
        self.age = age
        self.plan = plan
        self.visits = []

    def check_in(self, date_text):
        self.visits.append(date_text)

    def visit_count(self):
        return len(self.visits)

    def plan_price(self):
        prices = {
            "Monthly": 1200,
            "Quarterly": 3300,
            "Annual": 11000
        }
        return prices[self.plan]


# Create six members
member1 = Member("Aarav", 24, "Monthly")
member2 = Member("Diya", 29, "Monthly")
member3 = Member("Rohan", 35, "Quarterly")
member4 = Member("Meera", 22, "Annual")
member5 = Member("Kabir", 41, "Quarterly")
member6 = Member("Priya", 26, "Monthly")


# Add check-ins
member1.check_in("2026-03-01")
member1.check_in("2026-03-03")
member1.check_in("2026-03-05")

member2.check_in("2026-03-02")

member3.check_in("2026-03-01")
member3.check_in("2026-03-04")

member4.check_in("2026-03-02")
member4.check_in("2026-03-05")
member4.check_in("2026-03-07")
member4.check_in("2026-03-09")

member5.check_in("2026-03-03")

member6.check_in("2026-03-01")
member6.check_in("2026-03-04")
member6.check_in("2026-03-06")


# Store all members
members = [member1, member2, member3, member4, member5, member6]


# Calculate total revenue
total_revenue = sum(member.plan_price() for member in members)

# Find member with most visits
top_member = max(members, key=lambda member: member.visit_count())

# Prepare report
report = [
    f"Total Revenue: {total_revenue}",
    f"Member with Most Visits: {top_member.name}"
]

# Print report
for line in report:
    print(line)

# Save report to text file
with open("gym_report.txt", "w") as file:
    file.write("\n".join(report) + "\n")                    