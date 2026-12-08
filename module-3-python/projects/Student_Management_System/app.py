# Python File Handling – Case-Based Practical Tasks

# Topic: Store, Display, Search, Update and Delete Data Using Files
# Case Study 1: Student Management System
# Scenario: Develop a menu-driven Student Management System using Python file handling. Store all student records in a students.txt file.
# Tasks
# 1. Create a menu-driven program with the following options:
# - Add New Student
# - Display All Students
# - Search Student
# - Delete Student
# - Exit
# 2. Add Student: Accept the following details:
# - Student ID
# - Student Name
# - Age
# - Course
# - Mobile Number
# 3. Store all student records permanently in students.txt.

# 4. Display Students: Read and display all student records from the file.

# 5. Search Student: Search for a student using Student ID.

# 6. Delete Student: Delete a particular student record using Student ID.

# 7. Display an appropriate message if the student ID does not exist.

# 8. Prevent duplicate Student IDs.

# 9. Handle file-related exceptions using try-except.

# 10. Maintain the menu until the user selects Exit.

import os

# create a file
FILE = "students.txt"

# load data from file
def load_data():
    students = []

    if os.path.exists(FILE):
        try:
            with open(FILE, "r") as f:
                for line in f:
                    data = line.strip().split("|")

                    if len(data) == 5:
                        students.append({
                            "id": data[0],
                            "name": data[1],
                            "age": data[2],
                            "course": data[3],
                            "mobile": data[4]
                        })

        except (OSError, UnicodeError):
            print("Error while reading file!")

    return students


# write data in file
def save_data(data):
    try:
        with open(FILE, "w") as f:
            for s in data:
                f.write(
                    f'{s["id"]}|{s["name"]}|{s["age"]}|{s["course"]}|{s["mobile"]}\n'
                )

    except OSError:
        print("Error while saving data!")


# function for add students
def add_students():
    students = load_data()

    sid = input("Enter Student ID: ")

    if any(s["id"] == sid for s in students):
        print("Student ID already exists! Try another ID.")
        return

    name = input("Enter Student Name: ")
    age = input("Enter Student Age: ")
    course = input("Enter Student Course: ")
    mobile = input("Enter Mobile Number: ")

    students.append({
        "id": sid,
        "name": name,
        "age": age,
        "course": course,
        "mobile": mobile
    })

    save_data(students)
    print("Student Data Successfully Added!")


# function for display students
def display_students():
    students = load_data()

    print("================ Display All Students ================")

    if not students:
        print("No Student Records Found!")
        return

    for std in students:
        print("Student ID:", std["id"])
        print("Student Name:", std["name"])
        print("Age:", std["age"])
        print("Course:", std["course"])
        print("Mobile Number:", std["mobile"])
        print("------------------------------------------------")


# function for search students
def search_students():
    students = load_data()

    sid = input("Enter Student ID to Search: ")

    for s in students:
        if s["id"] == sid:
            print("Student Found!")
            print(s)
            return

    print("Student ID Not Found!")


# function for delete students
def delete_students():
    students = load_data()

    sid = input("Enter Student ID to Delete: ")

    updated = [s for s in students if s["id"] != sid]

    if len(updated) == len(students):
        print("Student ID Not Found!")
    else:
        save_data(updated)
        print("Student Successfully Deleted!")


# case based app
while True:

    print("==============================================")
    print("          STUDENT MANAGEMENT SYSTEM")
    print("==============================================")

    print("1. Add New Student")
    print("2. Display All Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    try:
        choice = int(input("Enter Your Choice: "))

        if choice == 1:
            add_students()

        elif choice == 2:
            display_students()

        elif choice == 3:
            search_students()

        elif choice == 4:
            delete_students()

        elif choice == 5:
            print("Thanks for Using Our App!")
            break

        else:
            print("Invalid Choice! Try Again.")

    except ValueError:
        print("Please Enter a Valid Number!")