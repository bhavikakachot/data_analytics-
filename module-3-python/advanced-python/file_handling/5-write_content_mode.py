with open("tuple.txt","w") as file:
    if file.mode=="w":
        txt1="tuple is imutable object it is a data types of python.\n"
        txt2="tuple are defined by () bracket."
        print(file.write(txt1))
        print(file.write(txt2))