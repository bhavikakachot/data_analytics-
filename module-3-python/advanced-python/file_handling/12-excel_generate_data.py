file=open("employee.xlsx","w")
if file.mode == "w":
    file.write("empid empname empsalary\n")
    file.write("1 John 50000\n")
    file.write("2 Alice 60000\n")
    file.write("3 Bob 55000\n")
    print("data written to the file successfully")
file.close()