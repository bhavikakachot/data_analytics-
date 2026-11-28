# a string is a set of charchter
# a string is enclosed within '' or ""
# a string is provides mutable objects
# a string can chnage \ add \ delete etc
# a string can defined as constructor or its name

print("------------ex-----------")
str2="abc"
print(str2)

print("-------------------string ex as constractor----------------")
str1=str("hyy abc")
print(str1)
print(type(str1))

print("-----------string is mutable---------------")
name=str("abc")
res=name.__len__()
print(res)

print("---------------------change---------------") 
str3="abc"
res=str3.capitalize()
print(res)

print("--------------upper()-------------")
str3="abc"
res=str3.upper()
print(res)

print("------------------lower()------------------")
str3="abc"
res=str3.lower()
print(res)

print("------------------join()------------------")
a="abc"
b="def"
c=" ".join([a,b])
print(c)
print(c.__len__())

print("------------------string slicing------------------")
name="abc"
name1="ddd"
print(name[0:2])
print(name[0:-2])
# reverce
print(name[::-1])

print("string all method")
name="radha"
print(name.__len__())
print(name.upper())
print(name.lower())
print(name.capitalize())
print(name.casefold())
print(name.count("a"))
print(name.encode())
print(name.endswith("a"))
print("".join([name,name1]))
print(name.startswith("r"))
print(name.find("d"))