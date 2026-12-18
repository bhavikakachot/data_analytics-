# Base class
class Member:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def monthly_fee(self):
        return 1200

    def describe(self):
        return f"Member Name: {self.name}, Age: {self.age}"


# Student Member
class StudentMember(Member):
    def __init__(self, name, age):
        super().__init__(name, age)

    def monthly_fee(self):
        return 960


# Premium Member
class PremiumMember(Member):
    def __init__(self, name, age, trainer_name):
        super().__init__(name, age)
        self.trainer_name = trainer_name

    def monthly_fee(self):
        return super().monthly_fee() + 800


# Function to calculate total income
def total_monthly_income(members):
    return sum(m.monthly_fee() for m in members)


# Create 8 members
members = [
    Member("Aarav", 25),
    Member("Diya", 28),
    Member("Rohan", 30),

    StudentMember("Priya", 20),
    StudentMember("Krisha", 21),
    StudentMember("Neha", 22),

    PremiumMember("Karan", 32, "Rahul"),
    PremiumMember("Meera", 35, "Amit")
]


# Count students using isinstance()
student_count = sum(
    1 for m in members if isinstance(m, StudentMember)
)

print("Total Monthly Income:", total_monthly_income(members))
print("Total Students:", student_count)


# Calculate count and income per class
classes = [Member, StudentMember, PremiumMember]

print("\nClass Name       Count       Income")
print("-----------------------------------")

for cls in classes:
    class_members = [m for m in members if type(m) == cls]

    count = len(class_members)
    income = sum(m.monthly_fee() for m in class_members)

    print(f"{cls.__name__:16} {count:<11} ₹{income}")