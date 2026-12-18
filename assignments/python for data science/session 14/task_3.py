import csv
import json
from pathlib import Path


folder = Path(__file__).resolve().parent
csv_path = folder / "fest_registrations.csv"
json_path = folder / "fest_registrations.json"

with csv_path.open("r", newline="", encoding="utf-8") as csv_file:
    registrations = []
    for row in csv.DictReader(csv_file):
        row["amount_inr"] = int(row["amount_inr"])
        registrations.append(row)

with json_path.open("w", encoding="utf-8") as json_file:
    json.dump(registrations, json_file, indent=2)

with json_path.open("r", encoding="utf-8") as json_file:
    loaded_registrations = json.load(json_file)

pass_holder_names = [
    registration["name"]
    for registration in loaded_registrations
    if registration["ticket_type"] == "Pass"
]

print("Pass holders:", pass_holder_names)
assert len(pass_holder_names) == 4