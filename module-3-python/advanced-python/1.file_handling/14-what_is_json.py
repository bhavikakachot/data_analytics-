# what is json?
# json stands for JavaScript Object Notation. 
# json data are used to fetch api in formate of .json.
# json store data in objects.
# json used import json inbulit module.

import json
employee={
    "id": 1,
    "name": "John",
    "age": 20,
    "department": "IT",
    "skills": ["python", "power Bi", "sql"]
}

with open("employee.json","w") as file:
    json.dump(employee, file)
    print("json file created successfully")

print(employee["name"])
print(employee["skills"][0])

# or (file content read in output)
# res=json.dumps(employee,indent=4)
# print(res)
