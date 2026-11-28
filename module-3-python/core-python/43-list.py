# list is a data type of python
# list is provides mutable object
# list provides or can be insert | delete | update | pop | append data inside
# list can be changable
# list will bae defind via as constructor like list()
# list defined always [] 
# dictionary can hold any type of data types ex. int | bool  | string
# list just like used as array

a=[10,20,30,40,"aa",20.4,True]
print(a)
print(type(a))

# print("------------defined as constructor-----------")
# a=list[10,20,30,40,"aa",20.4,True]
# print(a)


print("---------add new item in last---------")
a.append(50)
print(a)

print("---------add new item in specific position-----------")
a.insert(1,60)
print(a)

print("------------delete item form list---------")
print(a.pop())
print(a)

print("----------reverse a list-----------")
a.reverse()
print(a)



print("----------- Methods in List ----------")

a = [40, 10, 30, 10, 20]

# 1. reverse() - reverses the list
a.reverse()
print("reverse:", a)

# 2. insert() - inserts an item at a specific index
a.insert(1, 50)
print("insert:", a)

# 3. append() - adds an item at the end
a.append(60)
print("append:", a)

# 4. pop() - removes and returns an item
print("pop:", a.pop())

# 5. len() - returns the number of items
print("len:", len(a))

# 6. copy() - creates a shallow copy
print("copy:", a.copy())

# 7. clear() - removes all items
b = a.copy()
b.clear()
print("clear:", b)

# 8. index() - returns the first matching index
print("index:", a.index(10))

# 9. extend() - adds multiple items
a.extend([70, 80])
print("extend:", a)

# 10. count() - counts occurrences of an item
print("count:", a.count(10))

# 11. remove() - removes the first matching item
a.remove(10)
print("remove:", a)

# 12. sort() - sorts the list in ascending order
a.sort()
print("sort:", a)
