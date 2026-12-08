# Q14. Display Words in Reverse Order
# Write a Python program to read all words from a text file and display
# them in reverse order.
# with open("demo1.txt", "r") as file:
#     if file.mode == "r":
#         content = file.read()
#         words = content.split()
#         reversed_words = words[::-1]
#         print("Words in reverse order:")
#         for word in reversed_words:
#             print(word)

# or

with open("demo1.txt", "r") as file:
    if file.mode == "r":
        content = file.read()
        words = content.split()
        for word in reversed(words):
            print(word)