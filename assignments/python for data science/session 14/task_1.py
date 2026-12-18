import csv


first_names = [
    "Asha", "Rohan", "Meera", "Kabir", "Isha", "Dev",
    "Nisha", "Arjun", "Tara", "Vikram", "Pooja", "Neel",
]
departments = ["CSE", "Mech", "Civil", "EC"]

with open("fest_registrations.csv", "w", newline="", encoding="utf-8") as csv_file:
    writer = csv.writer(csv_file)
    writer.writerow(["reg_id", "name", "department", "ticket_type", "amount_inr"])

    for number, name in enumerate(first_names, start=1):
        ticket_type = "Pass" if number % 3 == 0 else "Day"
        amount_inr = 350 if ticket_type == "Pass" else 150
        department = departments[(number - 1) % len(departments)]
        writer.writerow([
            f"FEST{number:03d}",
            name,
            department,
            ticket_type,
            amount_inr,
        ])