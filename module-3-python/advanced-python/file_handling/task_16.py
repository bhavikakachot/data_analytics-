# Q16. Find Word Frequency
# Write a Python program to count the frequency of each word in a text
# file and display the result using a dictionary.

with open("demo1.txt", "r") as file:
    if file.mode == "r":
        content = file.read()
        words = content.split()
        word_frequency = {}
        for word in words:
            word_frequency[word] = word_frequency.get(word, 0) + 1
        print("Word Frequency:")
        for word, frequency in word_frequency.items():
            print(f"{word}: {frequency}")