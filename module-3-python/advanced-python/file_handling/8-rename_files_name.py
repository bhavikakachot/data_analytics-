import os
path="set.txt"

try:
    print(os.rename(path,"set_ex.txt"))
    print("file renamed successfully")

except FileNotFoundError:
    print("file not found")
except PermissionError:
    print("denied permission")