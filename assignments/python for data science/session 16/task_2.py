names = [
    "Asha", "Rohan", "Meera", "Kabir", "Isha", "Dev",
    "Nisha", "Arjun", "Tara", "Vikram", "Pooja", "Neel",
]
departments = [
    "CSE", "Mech", "Civil", "EC",
    "CSE", "Mech", "Civil", "EC",
    "CSE", "Mech", "Civil", "EC",
]
amounts = [150, 150, 350, 150, 150, 350, 150, 150, 350, 150, 150, 350]

for index, (name, department, amount) in enumerate(
    zip(names, departments, amounts), start=1
):
    print(f"{index:02d} | {name} | {department} | Rs {amount}")