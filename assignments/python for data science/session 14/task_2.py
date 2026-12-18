import csv


total_collection = 0
registrations_per_department = {}

with open("fest_registrations.csv", "r", newline="", encoding="utf-8") as csv_file:
    reader = csv.DictReader(csv_file)
    for registration in reader:
        total_collection += int(registration["amount_inr"])
        department = registration["department"]
        registrations_per_department[department] = (
            registrations_per_department.get(department, 0) + 1
        )

assert total_collection == 2600
assert registrations_per_department == {
    "CSE": 3,
    "Mech": 3,
    "Civil": 3,
    "EC": 3,
}

with open("fest_summary.txt", "w", encoding="utf-8") as summary_file:
    summary_file.write(f"Total collection: INR {total_collection}\n")
    summary_file.write(
        f"Registrations per department: {registrations_per_department}\n"
    )

with open("fest_summary.txt", "a", encoding="utf-8") as summary_file:
    summary_file.write("Prepared by Copilot\n")

with open("fest_summary.txt", "r", encoding="utf-8") as summary_file:
    print(summary_file.read())

with open("fest_summary.txt", "r", encoding="utf-8") as summary_file:
    line_count = len(summary_file.readlines())

print(f"Line count: {line_count}")