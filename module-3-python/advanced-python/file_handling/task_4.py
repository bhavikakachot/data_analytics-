# Q4. Count Characters
# Write a Python program to count the total number of characters in a text
# file.

with open("demo1.txt","w") as file:
    if file.mode=="w":
        file.write("Welcome to Python File Handling.")
        print("total number of characters written in the file:",file.tell())