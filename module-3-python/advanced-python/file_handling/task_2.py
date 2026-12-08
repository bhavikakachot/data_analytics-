# Q2. Read a File
# Write a Python program to read and display the complete content of`demo.txt`.
with open("demo.txt","r") as file:
    if file.mode=="r":
        content=file.read()
        print(content)
        