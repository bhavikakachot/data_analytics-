# Q5. Count Words
# Write a Python program to count the total number of words in a text file.

with open("demo1.txt","r") as file:
    if file.mode=="r":
        content=file.read()
        words=content.split()
        print("total number of words written in the file:",len(words))