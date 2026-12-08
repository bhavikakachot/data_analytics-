# Q13. Replace a Word
# Write a Python program to replace a particular word with another word
# throughout a text file and save the updated content.

with open("demo1.txt", "r") as file:
    if file.mode == "r":
        content = file.read()
        updated_content = content.replace("handling", "handle")
        with open("demo1.txt", "w") as file:
            if file.mode == "w":
                file.write(updated_content)
                print("Content updated successfully.")
