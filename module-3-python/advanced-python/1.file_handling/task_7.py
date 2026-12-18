# Q7. Display File Content Line by Line
# Write a Python program to read a file and display each line with its line number.
# with open("demo1.txt","r") as file:
#     if file.mode=="r":
#         content=file.readlines()
#         for line_number, line in enumerate(content, start=1):
#             print(f"Line {line_number}: {line.strip()}")

# or
with open("demo1.txt", "r") as file:
    if file.mode == "r":
        line_number=1
        lines=file.readlines()
        if not lines:
            print("File is empty")

        for line in lines:
            print(line_number, line, end="")
            line_number +=1

        