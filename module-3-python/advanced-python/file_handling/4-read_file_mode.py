# with open("list.txt","r") as file:
#     if file.mode=="r":
#         txt=file.read()
#         print(txt)

file=open("list.txt","r")
if file.mode=="r":
    txt=file.read()
    print(txt)
file.close()