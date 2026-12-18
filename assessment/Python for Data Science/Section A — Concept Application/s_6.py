import re

# Step 1: Raw customer phone numbers
text = """
9876543210
9123456789
12345
98765 43210
987654321
8765432109
"""

# Step 2: Create regular expression pattern
pattern = r'\b[6-9][0-9]{9}\b'

# Step 3: Extract valid phone numbers
valid_numbers = re.findall(pattern, text)

# Step 4: Display valid numbers
print("Valid Phone Numbers:")

for number in valid_numbers:
    print(number)

# Step 5: Count valid numbers
print("Total Valid Numbers:", len(valid_numbers))
