import json
import os
# create a file 
FILE="students.json"
# load data in formate json create a function
def load_data():
    if os.path.exists(FILE):
        with open(FILE,"r") as f:
            return json.load(f)
    return[]

# create a function for write a content in formate of .json
def save_data(data):
    with open(FILE,"w") as f:
        json.dump(data, f, indent=4)

# create a function for add students
def add_students():
    students=load_data()
    sid=int(input("Enter students ID :"))
    if any(s["id"]==sid for s in students):
        print("students ID already exists try with another ID")
        return 
    name=input("Enter students Name : ")
    age=input("Enter students Age : ")
    dep=input("Enter students Department : ")
    course=input("Enter students Course : ")
    
    # add all students data in students.json file 
    students.append({
        
        "id":sid,
        "name":name,
        "age":age,
        "dep":dep,
        "course":course
        
    })
    save_data(students)
    print("students data successfully Added !!!")
    
# create a function for display students
def display_students():
    students=load_data()
    print("=======================Display all data=============================")
    # iterate students 
    for std in students:
        print(std)
# create a function for search students
def search_students():
    students=load_data()
    sid=int(input("Enter students Id for search student  :"))
    for s in students:
        if s["id"]==sid:
            print(s)
            return 
    print("students not avaialble in list try with avaialble ID")
# create a function for delete students
def delete_students():
     students=load_data()
     sid=int(input("Enter students Id for Delete students  :"))
     updated=[s for s in students if s["id"]!=sid]
     if len(updated)==len(students):
         print("students id not available")
     else:
         save_data(updated)
         print("Students successfully deleted")
         

# case based app 
while True:
    print("==============================================")
    print("                 student management system app")
    print("==============================================")

    print("1. Add students")
    print("2. Display students")
    print("3. Search students")
    print("4. Delete students")
    print("5. Exit")
    # enter choice
    choice=int(input("Enter your choice :"))
    if choice==1:
        add_students()
    elif choice==2:
        display_students()
    elif choice==3:
        search_students()
    elif choice==4:
        delete_students()
    elif choice==5:
            print("Thanks for using our app Best of luck!!!")
            break
        