# define a file
file=open("dict.txt","w")
if file:
    print("file successfully opened")
else:
    print("file not opened successfully")

file.close()