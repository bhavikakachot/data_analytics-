class Member:
    def __init__(self, name, age, plan):
        self.name = name
        self.__age = age
        self.plan = plan
        self.visits = []

    # Getter method
    def get_age(self):
        return self.__age

    # Setter method
    def set_age(self, new_age):
        if 14 <= new_age <= 80:
            self.__age = new_age
        else:
            raise ValueError("Age must be between 14 and 80")


# Create Member object
member1 = Member("Aarav", 24, "Monthly")

# Test set_age with different values
test_ages = [25, 12, 81]

for age in test_ages:
    try:
        member1.set_age(age)
        print("Age updated successfully:", member1.get_age())

    except ValueError as e:
        print("Error:", e)