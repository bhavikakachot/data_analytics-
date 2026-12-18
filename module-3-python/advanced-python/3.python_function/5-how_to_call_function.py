# there are two way to call function
# 1. call by value
# 2. call by reference

# 1. call by value:
# if a function call by its values i.e. called function by value

# def display(fnm):
#     firstname="my name is:"+fnm + "\n"
#     res=firstname.upper()
#     print(res)
# display("abc")

# def display(fnm):
#     fnm=input("enter your name:")
#     res=fnm.upper()
#     print("my name is:",res)
# display("fnm")

# 2. function call by reference
def display(fnm,lnm):
    firstname="my first name is:"+fnm+"\n"
    lastname="my last name is:"+lnm
    print(firstname,lastname)
display("abc","nj")