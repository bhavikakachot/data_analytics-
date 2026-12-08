# with open("read_me.txt","w") as file:
#     content=file.write("This is a new line added to the file.")
#     print(content)

# read specified content of the file
with open("read_me.txt","r") as file:
    content=file.read(15)
    print(content)
    