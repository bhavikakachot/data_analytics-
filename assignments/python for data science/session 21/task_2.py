# Base class
class Member:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def monthly_fee(self):
        return 1200

    def describe(self):
        return f"Member Name: {self.name}, Age: {self.age}"


# Child class 1
class StudentMember(Member):
    def __init__(self, name, age):
        super().__init__(name, age)

    # Override monthly_fee()
    def monthly_fee(self):
        return 1200 - (1200 * 20 / 100)


# Child class 2
class PremiumMember(Member):
    def __init__(self, name, age, trainer_name):
        super().__init__(name, age)
        self.trainer_name = trainer_name

    # Override monthly_fee()
    def monthly_fee(self):
        return super().monthly_fee() + 800


# Create objects
member1 = Member("Aarav", 25)
member2 = StudentMember("Diya", 20)
member3 = PremiumMember("Rohan", 30, "Rahul")


# Store objects in a list
members = [member1, member2, member3]


# Polymorphism
for m in members:
    print(type(m).__name__, ":", m.monthly_fee())