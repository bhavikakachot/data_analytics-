import csv

# Save flat users into CSV file
filename = "jsonph_users.csv"

fieldnames = [
    'id', 'name', 'username', 'email',
    'city', 'lat', 'company'
]

with open(filename, 'w', newline='', encoding='utf-8') as file:

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()

    writer.writerows(flat_users)

print("CSV file saved successfully!")


# Read CSV file
with open(filename, 'r', newline='', encoding='utf-8') as file:

    reader = csv.DictReader(file)

    rows = list(reader)

    row_count = len(rows)
    column_count = len(reader.fieldnames)

    print("Row Count:", row_count)
    print("Column Count:", column_count)