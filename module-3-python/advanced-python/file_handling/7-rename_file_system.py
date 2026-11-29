import os
path="dict.txt"

try:
    print(os.rename(path,"set.txt"))
    print("file renamed successfully")

except FileNotFoundError:
    print("file not found")
except PermissionError:
    print("denied permission")