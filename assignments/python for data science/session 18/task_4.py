import re

def validate_contact(text):
    email_pattern = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+"
    mobile_pattern = r"[6-9][0-9]{9}"

    if re.fullmatch(email_pattern, text):
        return "email"
    elif re.fullmatch(mobile_pattern, text):
        return "mobile"
    else:
        return "invalid"


contacts = [
    "help@fastnet-example.com",
    "a.b@site.in",
    "9000000001",
    "5000000001",
    "name@@x.com",
    "90000",
    "info@host",
    "user_1@example.org"
]

results = [validate_contact(x) for x in contacts]

with open("regex_validation.txt", "w") as file:
    file.write("\n".join(results) + "\n")

print(*results, sep="\n")