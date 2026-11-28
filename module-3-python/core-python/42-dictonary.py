# dictionary is a data type of python
# dictionary is provides mutable object
# dictionary provides or can be insert | delete | update | pop | append data inside
# dictionary can be changable
# dictionary will bae defind via as constructor like dict()
# dictionary defined always {key:values} paired
# dictionary can hold any type of data types ex. int | bool  | string


employee={"id":1,
          "name":"radha",
          "age":20}
print(employee)
print(type(employee))

print("------------defined as constructor-----------")
employee=dict({"id":1,
          "name":"radha",
          "age":20,
          "city":"jnd"
          })
print(employee)

print("-------------specific key-----------")
print(employee["name"])
print(employee["name"],employee["age"])

print("-------------delete item in dictionary---------")
res=employee.pop("age")  
print(res)

print("------------all methods of dictonary----------")
# 1. pop() - removes key and returns its value
print(employee.pop("city"))

# 2. len() - counts key-value pairs
print(employee.__len__())  # or
print(len(employee))

# 3. copy() - creates a shallow copy
print(employee.copy())

# 4. get() - returns value of a key
print(employee.get("name"))

# 5. keys() - returns all keys
print(employee.keys())

# 6. values() - returns all values
print(employee.values())

# 7. fromkeys() - creates a NEW dictionary
print(dict.fromkeys(["id"]))

# 8. update() - adds or updates key-value pairs
employee.update({"salary": 25000})
print(employee)

# 9. clear() - removes all items
employee.clear()
print(employee)


