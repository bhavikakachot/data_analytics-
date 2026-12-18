# Q12. Find the Longest Word
# Write a Python program to find and display the longest word in a text file.

# with open("demo1.txt", "r") as file:
#     if file.mode == "r":
#         content = file.read()
#         words = content.split()
#         longest_word = max(words, key=len)
#         print("The longest word in the file is:", longest_word)

# or
with open("demo1.txt", "r") as file:
    if file.mode == "r":
        content = file.read()
        words = content.split()
        longest_word = ""
        for word in words:
            if len(word) > len(longest_word):
                longest_word = word
        print("The longest word in the file is:", longest_word)