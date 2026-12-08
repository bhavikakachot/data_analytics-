# Q6. Count Lines
# Write a Python program to count the total number of lines in a text
# file.
with open("demo1.txt","r") as file:
    if file.mode=="r":
        content=file.readlines()
        print("total number of lines written in the file:",len(content))