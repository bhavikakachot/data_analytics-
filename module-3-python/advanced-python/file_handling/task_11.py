# Q11. Copy File Content
# Write a Python program to copy all content from `demo1.txt` into
# another file named `destination.txt`.

with open("demo1.txt", "r") as file:
    if file.mode == "r":
        content = file.read()
        with open("destination.txt", "w") as dest_file:
            if dest_file.mode == "w":
                dest_file.write(content)
                print("Content copied to destination.txt successfully.")