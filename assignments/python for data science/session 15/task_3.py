import csv

from task_2 import InvalidTicketError, validate_row


fieldnames = ["reg_id", "name", "department", "ticket_type", "amount_inr"]
dirty_rows = [
    {"reg_id": "FEST001", "name": "Asha", "department": "CSE", "ticket_type": "Day", "amount_inr": "150"},
    {"reg_id": "FEST002", "name": "Rohan", "department": "Mech", "ticket_type": "Pass", "amount_inr": "350"},
    {"reg_id": "FEST003", "name": "Meera", "department": "Civil", "ticket_type": "Day", "amount_inr": "150"},
    {"reg_id": "FEST004", "name": "Kabir", "department": "EC", "ticket_type": "Day", "amount_inr": "150"},
    {"reg_id": "FEST005", "name": "Isha", "department": "CSE", "ticket_type": "Pass", "amount_inr": "350"},
    {"reg_id": "FEST006", "name": "Dev", "department": "Mech", "ticket_type": "VIP", "amount_inr": "150"},
    {"reg_id": "FEST007", "name": "Nisha", "department": "Civil", "ticket_type": "Day", "amount_inr": "350"},
    {"reg_id": "FEST008", "name": "Arjun", "department": "EC", "ticket_type": "Pass", "amount_inr": "350"},
    {"reg_id": "FEST009", "name": "Tara", "department": "CSE", "ticket_type": "Day", "amount_inr": "150"},
    {"reg_id": "FEST010", "name": "Vikram", "department": "Mech", "ticket_type": "Pass", "amount_inr": "abc"},
]

good = 0
bad = 0

try:
    with open("fest_dirty.csv", "w", newline="", encoding="utf-8") as dirty_file:
        writer = csv.DictWriter(dirty_file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(dirty_rows)

    with open("fest_dirty.csv", "r", newline="", encoding="utf-8") as dirty_file, \
            open("fest_clean.csv", "w", newline="", encoding="utf-8") as clean_file, \
            open("fest_errors.txt", "w", encoding="utf-8") as errors_file:
        reader = csv.DictReader(dirty_file)
        clean_writer = csv.DictWriter(clean_file, fieldnames=fieldnames)
        clean_writer.writeheader()

        for row in reader:
            try:
                validate_row(row)
            except (InvalidTicketError, ValueError) as error:
                errors_file.write(f"{row['reg_id']}: {error}\n")
                bad += 1
            else:
                clean_writer.writerow(row)
                good += 1

    assert good == 7
    assert bad == 3
finally:
    print("Processing complete")
    print(f"good={good} bad={bad}")