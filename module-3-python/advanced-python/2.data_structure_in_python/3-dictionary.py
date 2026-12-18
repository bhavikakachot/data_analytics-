# Dictionary is a part of data structures.
# Dictionary is used to store data in key:value pairs.
# Dictionary is defined using curly brackets {}.
# Dictionary is also defined using dict() constructor.
# Dictionary stores data in the form of key:value pairs.
# Dictionary can store any type of data as values i.e. int | boolean | string | list | tuple etc.
# Dictionary is a mutable data type (can be changed).
# Dictionary does not allow duplicate keys.
# Dictionary allows duplicate values.
# Dictionary maintains insertion order.
# Dictionary keys must be unique and immutable.
# Dictionary values can be of any data type.
# Dictionary does not support indexing and slicing.
# Dictionary values are accessed using their keys.
# Dictionary provides built-in methods like keys(), values(), items(), get(), update(), pop(), popitem(), clear() etc.
# Dictionary data type can be checked using type() method.

# emplty dictionary
student={}
print(student)

# with value
student={
    "name":"radha",
    "age":20
}
print(student)

# diffrent data types
student={
    "name":"radha",
    "age":20,
    "salary":55000.00,
    "active":True
}
print(student)

# access value using key(not index)
print(student["name"])

# access value using get()(secure way)
print(student.get("age"))

# give defult value using get()
print(student.get("city","unknown"))

# mutable
student["name"]="riya"
print(student)

# add new key-value
student["city"]="jnd"
print(student)

# update(1 or more key-value add/update)
student.update(
    {
        "department":"it",
        "date":"19-08-2026"
   }
)
print(student)

# del(remove key-value both)
del student["department"]
print(student)

# pop()(remove only key)
print(student.pop("date"))

# popitem()(remove last key-value pair)
print(student.popitem())

# clear()(remove all key-value)
print(student.clear())

# key() (display all keys)
student={
    "name":"radha",
    "age":20,
    "salary":55000.00,
    "active":True
}
print(student.keys())

# values()(display all values)
print(student.values())

# items()
print(student.items())

# items in loop
for students in student.items():
    print(students)

# in
print("salary" in student)

# loop
for key in student.keys():
    print(key)

for values in student.values():
    print(values)

for key,value in student.items():
    print(key,value)

# len()
print(len(student))

# nested dictinary
employees={
           "emp1": {"name":"radha"},
          "emp2": {"city":"jnd"}
          }
print(employees["emp1"]["name"])

# dictionary with list
employees={
    "name":"radha",
    "skills":["python","sql","power-bi"]
}
print(employees["skills"])

# specific skill
print(employees["skills"][0])

# list of dictionares
employees=[
    {"name":"radha","age":20},
    {"name":"priya","age":21}
]

# dictionary comprehension
num=[1,2,3,4]
squares={n*n for n in num }
print(squares)

# dictionary comprehension 
num=[1,2,3,4]
squares={n*n for n in num if n>2}
print(squares)

