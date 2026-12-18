# define a file
file=open("tuple.txt","r")
if file:
    print("file successfully opened")
else:
    print("file not opened successfully")

file.close()