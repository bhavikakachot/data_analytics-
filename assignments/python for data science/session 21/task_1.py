# Base class (Parent class)
class Member:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def monthly_fee(self):
        return 1200

    def describe(self):
        return f"Member Name: {self.name}, Age: {self.age}, Monthly Fee: {self.monthly_fee()}"


# Child class 1
class StudentMember(Member):
    def __init__(self, name, age):
        super().__init__(name, age)


# Child class 2
class PremiumMember(Member):
    def __init__(self, name, age, trainer_name):
        super().__init__(name, age)
        self.trainer_name = trainer_name

    def describe(self):
        return f"Member Name: {self.name}, Age: {self.age}, Monthly Fee: {self.monthly_fee()}, Trainer: {self.trainer_name}"


# Create objects
member1 = Member("Aarav", 25)

member2 = StudentMember("Diya", 20)

member3 = PremiumMember("Rohan", 30, "Rahul")


# Print descriptions
print(member1.describe())
print(member2.describe())
print(member3.describe())