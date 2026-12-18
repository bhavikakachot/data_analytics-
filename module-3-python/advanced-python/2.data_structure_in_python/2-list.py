# List is a part of data structures.
# List is used to store multiple values in a single variable.
# List is defined using square brackets [].
# List is also defined using list() constructor.
# List can store any type of data i.e. int | boolean | string | tuple | dictionary etc.
# List is a mutable data type (can be changed).
# List allows duplicate values.
# List maintains insertion order.
# List supports positive and negative indexing.
# List supports slicing to access a part of a list.
# List supports adding, removing and updating elements.
# List provides built-in methods like append(), extend(), insert(), remove(), pop(), sort(), reverse(), clear() etc.
# List data type can be checked using type() method.

num=[1,2,3]
print(num)

# emplty list
num=[]
print(num)

# diffrent data types
data=[1,"bhavika",500000.00,True]
print(data)

# duplicate values
num=[10,20,10]
print(num)

# list indexing
num=[10,20,30]
print(num[1])

# negative indexing
print(num[-1])

# list slicing
print(num[1:3])

# start slicing
print(num[:3])

# end slicing
print(num[2:])

# nagative slicing
print(num[-3:-1])

# list mutable
num=[10,20,30]
num[1]=50
print(num)

# len()
print(len(num))

# list concatenation
list1=[10,20,30]
list2=[30,40,50]
result=list1+list2
print(result)

# list repetation
print(num*3)

# append()
num.append(40)
print(num)

# insert
num.insert(1,50)
print(num)

# extend()
num2=[60,70,80]
num.extend(num2)
print(num)

#remove
num.remove(10)
print(num)

#pop
num.pop(1)
print(num)

#last element pop
num.pop()
print(num)

# clear()
num.clear()
print(num)

#index()
num=[10,20,30]
print(num.index(20))

# count()
num=[10,20,10,30,10]
print(num.count(10))

# sort accending
num.sort()
print(num)

# sort desending
num.sort(reverse=True)
print(num)

#reverse()
num.reverse()
print(num)

#in
print(20 in num)

# not in
print(80 not in num)

# list with loop
num=[10,20,30,40]
for values in num:
    print(values)


for number in num:
    if number>30:
        print(number)

# normal way to create list from existing list
num=[1,2,3,4]
square=[]
for n in num:
    square.append(n*n)
print(square)

# list comprehension way
num=[1,2,3,4]
square=[n*n for n in num]
print(square)

# list comprehension way with condition
num=[1,2,3,4]
square=[n*n for n in num if n>2]
print(square)

# nested list
data=[
        [1,2,3],
        [4,5,6]
    ]
print(data[0][1])

# coping list
num2=num.copy()
print(num2)

# min(),max(),sum()
print(min(num))
print(max(num))
print(sum(num))

# avarage using sum() and len()
avarage=sum(num)/len(num)
print(avarage)


#que: find sales grater than 20000
sales=[20000,30000,40000,50000]
for sale in sales:
    if sale>20000:
        print(sale)

#que: create a feature names list and add "income" 
fetures=["age","experince"]
fetures.append("income")
print(fetures)

# q1. how to find last element?
num=[10,20,30,40,10]
print(num[-1])

#Q2. How can you find how many times each duplicate value appears in a list?

#q3. find maximum salary from the list
print(max(num))

#q4. find salary grater than 30000
salarys=[10000,20000,30000,40000,50000]
result=[salary for salary in salarys if salary>20000]
print(result)


