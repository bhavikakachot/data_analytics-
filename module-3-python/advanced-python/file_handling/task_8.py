# Q8. Search a Word
# Write a Python program to search for a particular word in a text file
# and display whether it exists.
with open("demo1.txt","r") as file:
    if file.mode=="r":
        content=file.read()
        word_to_search="Python"
        if word_to_search in content:
            print(f"The word '{word_to_search}' exists in the file.")
        else:
            print(f"The word '{word_to_search}' does not exist in the file.")


