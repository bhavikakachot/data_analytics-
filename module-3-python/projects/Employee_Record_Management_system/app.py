
# Case Study 2: Employee Record Management System

# Scenario: A company wants to maintain employee records using Python file handling. Develop an Employee Management System that stores records in an employee.txt file.
# Tasks
# 1. Create a menu-driven program with the following options:
# - Add Employee
# - Display All Employees
# - Search Employee
# - Delete Employee
# - Update Employee Salary
# - Exit
# 2. Add Employee: Accept the following details:
# - Employee ID
# - Employee Name
# - Department
# - Designation
# - Salary
# 3. Store employee records permanently in employee.txt.

# 4. Display Employees: Read and display all employee records from the file.

# 5. Search Employee: Search for an employee using Employee ID.

# 6. Delete Employee: Remove an employee record using Employee ID.

# 7. Update Salary: Search for an employee using Employee ID and update their salary.

# 8. Display a suitable message when an employee record is not found.

# 9. Prevent duplicate Employee IDs.

# 10. Use temporary files to perform update and delete operations.

# 11. Handle file-related exceptions using try-except.

# 12. Maintain the menu until the user selects Exit.


import os

# create a file
FILE = "employee.txt"


# load data from file
def load_data():
    employees = []

    if os.path.exists(FILE):
        try:
            with open(FILE, "r") as f:
                for line in f:
                    data = line.strip().split("|")

                    if len(data) == 5:
                        employees.append({
                            "id": data[0],
                            "name": data[1],
                            "department": data[2],
                            "designation": data[3],
                            "salary": data[4]
                        })

        except (OSError, UnicodeError):
            print("Error while reading file!")

    return employees


# write data in file
def save_data(data):
    try:
        with open(FILE, "w") as f:
            for e in data:
                f.write(
                    f'{e["id"]}|{e["name"]}|{e["department"]}|{e["designation"]}|{e["salary"]}\n'
                )

    except OSError:
        print("Error while saving data!")


# function for add employees
def add_employee():
    employees = load_data()

    eid = input("Enter Employee ID: ")

    if any(e["id"] == eid for e in employees):
        print("Employee ID Already Exists!")
        return

    name = input("Enter Employee Name: ")
    department = input("Enter Department: ")
    designation = input("Enter Designation: ")
    salary = input("Enter Salary: ")

    employees.append({
        "id": eid,
        "name": name,
        "department": department,
        "designation": designation,
        "salary": salary
    })

    save_data(employees)
    print("Employee Successfully Added!")


# function for display employees
def display_employees():
    employees = load_data()

    print("================ Display All Employees ================")

    if not employees:
        print("No Employee Records Found!")
        return

    for emp in employees:
        print("Employee ID:", emp["id"])
        print("Employee Name:", emp["name"])
        print("Department:", emp["department"])
        print("Designation:", emp["designation"])
        print("Salary:", emp["salary"])
        print("------------------------------------------------")


# function for search employees
def search_employee():
    employees = load_data()

    eid = input("Enter Employee ID to Search: ")

    for e in employees:
        if e["id"] == eid:
            print("Employee Found!")
            print(e)
            return

    print("Employee ID Not Found!")


# function for delete employees using temporary file
def delete_employee():
    eid = input("Enter Employee ID to Delete: ")

    found = False

    try:
        with open(FILE, "r") as f:
            with open("temp.txt", "w") as temp:

                for line in f:
                    data = line.strip().split("|")

                    if data[0] == eid:
                        found = True
                    else:
                        temp.write(line)

        if found:
            os.replace("temp.txt", FILE)
            print("Employee Successfully Deleted!")
        else:
            os.remove("temp.txt")
            print("Employee ID Not Found!")

    except FileNotFoundError:
        print("Employee File Not Found!")

    except OSError:
        print("File Operation Error!")


# function for update employee salary using temporary file
def update_salary():
    eid = input("Enter Employee ID to Update Salary: ")

    found = False

    try:
        with open(FILE, "r") as f:
            with open("temp.txt", "w") as temp:

                for line in f:
                    data = line.strip().split("|")

                    if data[0] == eid:
                        new_salary = input("Enter New Salary: ")
                        data[4] = new_salary
                        found = True

                        temp.write("|".join(data) + "\n")

                    else:
                        temp.write(line)

        if found:
            os.replace("temp.txt", FILE)
            print("Salary Successfully Updated!")
        else:
            os.remove("temp.txt")
            print("Employee ID Not Found!")

    except FileNotFoundError:
        print("Employee File Not Found!")

    except OSError:
        print("File Operation Error!")


# case based app
while True:

    print("==============================================")
    print("         EMPLOYEE MANAGEMENT SYSTEM")
    print("==============================================")

    print("1. Add Employee")
    print("2. Display All Employees")
    print("3. Search Employee")
    print("4. Delete Employee")
    print("5. Update Employee Salary")
    print("6. Exit")

    try:
        choice = int(input("Enter Your Choice: "))

        if choice == 1:
            add_employee()

        elif choice == 2:
            display_employees()

        elif choice == 3:
            search_employee()

        elif choice == 4:
            delete_employee()

        elif choice == 5:
            update_salary()

        elif choice == 6:
            print("Thanks for Using Our App!")
            break

        else:
            print("Invalid Choice! Try Again.")

    except ValueError:
        print("Please Enter a Valid Number!")

