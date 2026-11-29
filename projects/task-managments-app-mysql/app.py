import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import openpyxl
import mysql.connector
from mysql.connector import Error

# create a databse connection
try:
    conn=mysql.connector.connect(
        host="127.0.0.1",
        port=3306,
        user="root",
        password="",
        database="task_db_managment_app"
    )
    if conn.is_connected():
        print("database successfully connected ")

    # create a table scema inside of database
    cur=conn.cursor()
    # create table country
    cur.execute("""
                CREATE TABLE IF NOT EXISTS tbl_country(
                    cid INT PRIMARY KEY AUTO_INCREMENT,
                    cname varchar(255),
                    created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
    """)
    # create table state
    cur.execute("""
                create table if not exists tbl_state(
                    sid INT PRIMARY KEY AUTO_INCREMENT,
                    sname varchar(255),
                    cid int,
                    FOREIGN KEY(cid) REFERENCES tbl_country(cid),
                    created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
    """)
    # create table city
    cur.execute("""
                create table if not exists tbl_city(
                    ctid INT PRIMARY KEY AUTO_INCREMENT,
                    ctname varchar(255),
                    sid int,
                    FOREIGN KEY(sid) REFERENCES tbl_state(sid),
                    created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
    """)
    # employee table
    cur.execute("""
                create table if not exists tbl_employee(
                    empid int primary key auto_increment,
                    empname varchar(255),
                    age int,
                    mobile bigint,
                    cid int,
                    sid int,
                    ctid int,
                    FOREIGN KEY(cid) REFERENCES tbl_country(cid),
                    FOREIGN KEY(sid) REFERENCES tbl_state(sid),
                    FOREIGN KEY(ctid) REFERENCES tbl_city(ctid),
                    created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
    """)

    # task table
    cur.execute("""
                create table if not exists tbl_tasks(
                    taskid int primary key auto_increment,
                    title varchar(255),
                    empid int,
                    FOREIGN KEY (empid) REFERENCES tbl_employee(empid),
                    status varchar(255),
                    tasktype varchar(255),
                    created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
    """)
    conn.commit()
    print("tables sucessfully created")

    # add data in tables
    print("===select chice 1 for add country:=====")
    print("===select chice 2 for add state:=====")
    print("===select chice 3 for add city:=====")
    print("===select chice 4 for add employee:=====")
    print("===select chice 5 for add task:=====")
    print("===select chice 6 for add display all task:=====")
    print("===select chice 7 for exit from programs:=====")
    while True:
        choice=int(input("enter your choice:"))
        if choice==1:
            cname=input("enter country name:")
            data=(cname,)
            cur.execute(""" insert into tbl_country(cname) values(%s) """,data)
            conn.commit()
            print("country added sucessfully")

        elif choice==2:
            sname=input("enter state name:")
            cid=int(input("enter your country id:"))
            data=(sname,cid)
            cur.execute(""" insert into tbl_state(sname,cid) values(%s,%s) """,data)
            conn.commit()
            print("state added sucessfully")

        elif choice==3:
            ctname=input("enter city name:")
            sid=int(input("enter your state id:"))
            data=(ctname,sid)
            cur.execute(""" insert into tbl_city(ctname,sid) values(%s,%s) """,data)
            conn.commit()
            print("city added sucessfully")

        elif choice==4:
            empname=input("enter employee name:")
            age=int(input("enter employee age:"))
            mobile=int(input("enter employee mobile number:"))
            cid=int(input("enter cid:"))
            sid=int(input("enter sid:"))
            ctid=int(input("enter ctid:"))

            data=(empname,age,mobile,cid,sid,ctid)
            cur.execute(""" insert into tbl_employee(empname,age,mobile,cid,sid,ctid) values(%s,%s,%s,%s,%s,%s) """,data)
            conn.commit()
            print("employee added sucessfully")
        
        elif choice==5:
            title=input("enter task title:")
            empid=int(input("enter employee id:"))
            status=input("enter task status:")
            tasktype=input("enter tasktype:")
            data=(title,empid,status,tasktype)
            cur.execute(""" insert into tbl_tasks(title,empid,status,tasktype) values(%s,%s,%s,%s) """,data)
            conn.commit()
            print("task added sucessfully")

        elif choice==6:
            select="select * from tbl_tasks"
            df=pd.read_sql(select,conn)
            print(df)
            conn.commit()

        elif choice==7:
            print("thanks for using ::)")
            conn.commit()


    conn.close()

except Error as e:
    print("somthing went wrong databse not connected",e)
