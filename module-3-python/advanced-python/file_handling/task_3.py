# Q3. Append Data
# Write a Python program to append
# `Python is an easy programming language.` to an existing file without
# deleting its previous content.

with open("demo.txt","a") as file:
    if file.mode=="a":
        file.write("\nPython is an easy programming language.")
        print("data appended successfully.")