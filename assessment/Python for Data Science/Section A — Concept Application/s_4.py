# # SCENARIO 4 — USER ACCOUNT MODEL USING OOP

# ## Step 1: Understand the Problem

# A food delivery platform has three types of users:

# 1. Customer
# 2. DeliveryPartner
# 3. Admin

# Each user needs a different profile summary when `display_profile()` is called.

# **Solution:** Use inheritance, method overriding and polymorphism.

# ## Step 2: Create a Base Class

# Create a parent class called `User`.

# It contains common attributes:
# - name
# - email

# ```python
# class User:
#     def __init__(self, name, email):
#         self.name = name
#         self.email = email

#     def display_profile(self):
#         return f"User: {self.name}, Email: {self.email}"
# ```

# ## Step 3: Create Child Classes

# Create three child classes that inherit from `User`.

# ### A. Customer Class

# ```python
# class Customer(User):
#     def __init__(self, name, email, address):
#         super().__init__(name, email)
#         self.address = address

#     def display_profile(self):
#         return f"Customer: {self.name}, Address: {self.address}"
# ```

# ### B. DeliveryPartner Class

# ```python
# class DeliveryPartner(User):
#     def __init__(self, name, email, vehicle):
#         super().__init__(name, email)
#         self.vehicle = vehicle

#     def display_profile(self):
#         return f"Delivery Partner: {self.name}, Vehicle: {self.vehicle}"
# ```

# ### C. Admin Class

# ```python
# class Admin(User):
#     def __init__(self, name, email, department):
#         super().__init__(name, email)
#         self.department = department

#     def display_profile(self):
#         return f"Admin: {self.name}, Department: {self.department}"
# ```

# ## Step 4: Create Objects

# ```python
# customer = Customer("Amit", "amit@gmail.com", "Rajkot")

# partner = DeliveryPartner(
#     "Neha", "neha@gmail.com", "Bike"
# )

# admin = Admin("Raj", "raj@gmail.com", "Management")
# ```

# ## Step 5: Call display_profile()

# ```python
# print(customer.display_profile())
# print(partner.display_profile())
# print(admin.display_profile())
# ```

# **Output:**

# ```text
# Customer: Amit, Address: Rajkot
# Delivery Partner: Neha, Vehicle: Bike
# Admin: Raj, Department: Management
# ```

# ## Step 6: Create a Mixed List Using Polymorphism

# Polymorphism allows the same method to behave differently depending on the object.

# ```python
# users = [customer, partner, admin]

# for user in users:
#     print(user.display_profile())
# ```

# **Output:**

# ```text
# Customer: Amit, Address: Rajkot
# Delivery Partner: Neha, Vehicle: Bike
# Admin: Raj, Department: Management
# ```

# ## Step 7: Understand the Runtime Problem

# Suppose `display_profile()` is defined only in some child classes and is not defined in the base class.

# If a new subclass does not implement this method, calling it will produce:

# ```text
# AttributeError:
# 'SupportStaff' object has no attribute 'display_profile'
# ```

# This is a runtime error.

# ## Step 8: Redesign the Base Class

# The solution is to define a default `display_profile()` method inside the base class.

# ```python
# class User:
#     def __init__(self, name, email):
#         self.name = name
#         self.email = email

#     def display_profile(self):
#         return f"User: {self.name}, Email: {self.email}"
# ```

# Now every child class inherits this method.

# - Customer can override it.
# - DeliveryPartner can override it.
# - Admin can override it.
# - New subclasses can use the default method if they do not override it.

# ## Step 9: Test With a New Subclass

# ```python
# class SupportStaff(User):
#     pass

# staff = SupportStaff("Mira", "mira@gmail.com")

# users = [customer, partner, admin, staff]

# for user in users:
#     print(user.display_profile())
# ```

# **Output:**

# ```text
# Customer: Amit, Address: Rajkot
# Delivery Partner: Neha, Vehicle: Bike
# Admin: Raj, Department: Management
# User: Mira, Email: mira@gmail.com
# ```

# The loop does not crash because every subclass inherits `display_profile()` from `User`.

# ## Step 10: Final Conclusion

# Inheritance allows child classes to reuse common properties from the parent class.

# Method overriding allows different user types to provide their own profile summaries.

# Polymorphism allows the same method to work differently for different objects.

# Defining a default `display_profile()` method in the base class prevents the missing-method `AttributeError` when new subclasses are added.