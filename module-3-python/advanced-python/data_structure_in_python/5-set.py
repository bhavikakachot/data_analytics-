# Set is a part of data structures.
# Set is used to store multiple values in a single variable.
# Set is defined using curly brackets {}.
# Set is also defined using set() constructor.
# Set can store different types of data i.e. int | boolean | string | tuple etc.
# Set is a mutable data type (can be changed).
# Set does not allow duplicate values.
# Set does not maintain insertion order.
# Set does not support indexing and slicing.
# Set automatically removes duplicate values.
# Set does not allow mutable elements like list, dictionary and set inside it.
# Set supports adding and removing elements.
# Set provides built-in methods like add(), update(), remove(), discard(), pop(), clear() etc.
# Set supports mathematical operations like union, intersection, difference and symmetric difference.
# Set data type can be checked using type() method.

#q1. remove duplicate value from the set
num=[10,20,10,30]
unique_num=(set(num))
print(unique_num)

# normal set
num={10,20,30}
print(num)

# duplicate values
num={10,20,30,10,10}
print(num)

# empty set
num=set()
print(type(num))

# for unique value
num=[10,20,10,30,10]
unique_num=set(num)
print(unique_num)

# for access value(using loop)
num={10,20,30,40}
for values in num:
    print(values)

# add(add 1 element)
num.add(50)
print(num)

# update()(add multipal element)
num.update([60,70])
print(num)

# remove()(specific value remove, if value not give error)
num.remove(30)
print(num)

# discard()(specific value remove, if value not give error)
num.discard(40)
print(num)

# pop()(remove one element )
num.pop()
print(num)

# clear()
num.clear()
print(num)

# len()
num={10,20,30,40}
print(len(num))

# in/not in
print(10 in num)
print (70 not in num)

# set union(|)
a={1,2,3}
b={3,4,5}
result=a|b
print(result)
# or
result=a.union(b)
print(result)

# set intersection(&)
result=a&b
print(result)
# or
result=a.intersection(b)
print(result)

# set diffrence
result=a-b
print(result)
#or
result=a.difference(b)
print(result)

# or
result=b-a
print(result)
#or
result=b.difference(a)
print(result)

# symetric diffrence
result=a^b
print(result)
# or
result=a.symmetric_difference(b)
print(result)

# set comparision
#issubset
a={1,2}
b={1,2,3,4}
print(b.issubset(a))

# issuperset
print(a.issuperset(b))

# isdisjoint
print(a.isdisjoint(b))

# set loop
for value in a:
    print(value)

# list-set
a=[10,20,10]
b=set(a)
print(b)

# set-list
a={10,20,30}
b=list(a)
print(b)

# set comprehension
num={10,20,30}
result={n*n for n in num}
print(result)

# frozenset()(for immutable)
data=frozenset([1,2,3])
print(data)



