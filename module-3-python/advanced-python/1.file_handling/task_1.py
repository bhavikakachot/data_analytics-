# Q1. Create a File
# Write a Python program to create a file named `demo.txt` and write
# `Welcome to Python File Handling.` into it.
with open("demo.txt","w") as file:
        if file.mode == "w":
            file.write("welcome to python file handling.")
            print("File created and text written successfully.")