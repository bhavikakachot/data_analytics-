# w.a.p. to print list
num=[10,20,30,40,50]
print(num)
print(type(num))

print("----------access list items-----")
print("first item:",num[0])
print("last item:",num[-1])  # or
print("last item:",num[4])
print("second item:",num[1])
print("third item:",num[2])
print("fourth item:",num[3])

print("-------------calculate the list length-----------")
print("length of list:",len(num))

print("------------remove an item from list----------")
print(num.remove(30))
print(num)

print("-----update a list--------")
num[2]=60
print(num)

print("------sort list---------")
num.sort()
print("ascending order:",num)

num.sort(reverse=True)
print("descanding order:",num)

print("-----------find min number from list-------")
smallest=num[0]
for number in num:
    if number < smallest:
        smallest=number
print("minimum number:",smallest) 

print("-----------find max number from list-------")
largest=num[0]
for number in num:
    if number > largest:
        largest=number
print("maximum number:",largest) 
