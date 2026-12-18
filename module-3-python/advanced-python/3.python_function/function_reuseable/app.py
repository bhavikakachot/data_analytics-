import calc_app
print("press 1 for addition")
print("press 2 for substraction")
print("press 3 for multiplication")
print("press 4 for division")
print("press 5 for module")
print("press 6 for simple interest")
print("press 0 for exit")

while True:
    choice=int(input("enter your choices:"))
    if choice==1:
        print(calc_app.add("a","b"))
    elif choice==2:
        print(calc_app.sub("a","b"))
    elif choice==3:
        print(calc_app.mul("a","b"))
    elif choice==4:
        print(calc_app.div("a","b"))
    elif choice==5:
        print(calc_app.mod("a","b"))
    elif choice==6:
        print(calc_app.si("p","n","r"))
    else:
        print("thanks for using our calculator app")
        break
    