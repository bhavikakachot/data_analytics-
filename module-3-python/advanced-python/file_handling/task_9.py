# Q9. Count Vowels
# Write a Python program to count the total number of vowels (`a`, `e`,
# `i`, `o`, `u`) in a text file.

# with open("demo1.txt","r") as file:
#     if file.mode=="r":
#         content=file.read()
#         vowels = "aeiouAEIOU"
#         vowel_count = sum(1 for char in content if char in vowels)
#         print("total number of vowels written in the file:", vowel_count)

# or
with open("demo1.txt", "r") as file:
    if file.mode == "r":
        content=file.read()
        count=0
        for ch in content:
            if ch.lower() in "aeiou" or ch.upper() in "AEIOU":
                count+=1
        print("Total number of vowels in the file:", count)
