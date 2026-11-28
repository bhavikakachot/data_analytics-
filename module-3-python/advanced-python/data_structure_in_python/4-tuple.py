# Tuple is a part of data structures.
# Tuple is used to store multiple values in a single variable.
# Tuple is defined using round brackets ().
# Tuple is also defined using tuple() constructor.
# Tuple can store any type of data i.e. int | boolean | string | list | dictionary etc.
# Tuple is an immutable data type (cannot be changed directly).
# Tuple allows duplicate values.
# Tuple maintains insertion order.
# Tuple supports positive and negative indexing.
# Tuple supports slicing to access a part of a tuple.
# Tuple supports different types of data in a single tuple.
# Tuple allows nested tuples.
# Tuple provides built-in methods like count() and index().
# Tuple data type can be checked using type() method.

# normal tuple
num=(10,20,30)
print(num)

# diffrent data types
data=("a",1,7.0,True)
print(data)

# duplicate values
num=(10,20,30,10)
print(num)

# single element tuple 
num=(10,) #  is compalasory without , this khnown as int
print(num)

# tuple indexing
num=(10,20,30)
print(num[0])

# negative indexing
print(num[-1])

# tuple slicing
print(num[0:2])

# negative slicing
print(num[-2:-1])

# len()

print(len(num))

# tuple concatenation
a=(1,2,3)
b=(3,4,5)
result=a+b
print(result)

# tuple repetation
print(num*2)

# count()
num=(10,20,30,10)
print(num.count(10))

# index()
print(num.index(30))

# in 
print(10 in num)

# not in
print(60 not in num)

# tuple loop
num=(10,20,30)
for number in num:
    print(number)

# tuple unpaking
employee=("radha","it",100000)
name,department,salary=employee
print(name)
print(department)
print(salary)

# nested tuple
data=(
    ("bhavika","it"),
    ("radha","cse")
    )
print(data[0][0])

# tuple() function
num=[10,20,30]
result=tuple(num)
print(result)

# min(),max(),sum()
num=(10,20,30)
print(min(num))
print(max(num))
print(sum(num))








