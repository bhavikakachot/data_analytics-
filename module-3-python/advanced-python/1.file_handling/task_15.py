# Q15. Remove Blank Lines
# Write a Python program to remove all blank lines from a text file and
# save the updated content.

# with open("demo.txt", "r") as file:
#     if file.mode == "r":
#         content = file.readlines()
#         updated_content = [line for line in content if line.strip() != ""]
#         with open("demo.txt", "w") as file:
#             if file.mode == "w":
#                 file.writelines(updated_content)
#                 print("Blank lines removed successfully.")

# or
with open("demo.txt", "r") as file:
    if file.mode == "r":
        content = file.readlines()
        with open("demo.txt", "w") as file:
            for line in content:
                if line.strip():
                    file.write(line)
            print("Blank lines removed successfully.")
