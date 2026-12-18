
# Q10. Count Uppercase and Lowercase Characters
# Write a Python program to count uppercase and lowercase characters
# separately in a text file.
# with open("demo1.txt","r") as file:
#     if file.mode=="r":
#         content=file.read()
#         uppercase_count = sum(1 for char in content if char.isupper())
#         lowercase_count = sum(1 for char in content if char.islower())
#         print("total number of uppercase characters written in the file:", uppercase_count)
#         print("total number of lowercase characters written in the file:", lowercase_count)

# or
with open("demo1.txt", "r") as file:
    if file.mode == "r":
        content = file.read()
        uppercase_count = 0
        lowercase_count = 0
        for ch in content:
            if ch.isupper():
                uppercase_count += 1
            elif ch.islower():
                lowercase_count += 1
        print("Total number of uppercase characters in the file:", uppercase_count)
        print("Total number of lowercase characters in the file:", lowercase_count)