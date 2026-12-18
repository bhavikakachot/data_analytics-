import re


with open("recharge_sms.txt", "r", encoding="utf-8") as sms_file:
    sms_text = sms_file.read()

cleaned_text = re.sub(r"\b\d{7}(\d{3})\b", r"XXXXXXX\1", sms_text)
cleaned_text = re.sub(
    r"(\d{2})/(\d{2})/(\d{4})",
    r"\3-\2-\1",
    cleaned_text,
)

with open("recharge_sms_clean.txt", "w", encoding="utf-8") as cleaned_file:
    cleaned_file.write(cleaned_text)

for line in cleaned_text.splitlines()[:3]:
    print(line)