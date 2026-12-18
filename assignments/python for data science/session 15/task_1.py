import csv
from pathlib import Path


registrations_path = Path("fest_registrations.csv")

if not registrations_path.exists():
    first_names = [
        "Asha", "Rohan", "Meera", "Kabir", "Isha", "Dev",
        "Nisha", "Arjun", "Tara", "Vikram", "Pooja", "Neel",
    ]
    departments = ["CSE", "Mech", "Civil", "EC"]
    fieldnames = ["reg_id", "name", "department", "ticket_type", "amount_inr"]

    with registrations_path.open(
        "w", newline="", encoding="utf-8"
    ) as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
        writer.writeheader()
        for number, name in enumerate(first_names, start=1):
            ticket_type = "Pass" if number % 3 == 0 else "Day"
            writer.writerow(
                {
                    "reg_id": f"FEST{number:03d}",
                    "name": name,
                    "department": departments[(number - 1) % len(departments)],
                    "ticket_type": ticket_type,
                    "amount_inr": 350 if ticket_type == "Pass" else 150,
                }
            )


def load_registrations(path):
    try:
        with open(path, "r", newline="", encoding="utf-8") as csv_file:
            registrations = list(csv.DictReader(csv_file))
    except FileNotFoundError:
        print(f"File not found: {path}")
        return []
    else:
        print(f"Loaded {len(registrations)} rows")
        return registrations
    finally:
        print("Load finished")


registrations = load_registrations("fest_registrations.csv")
assert len(registrations) == 12

missing_registrations = load_registrations("missing.csv")
assert missing_registrations == []