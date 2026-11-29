import pandas as pd
import sqlite3
import matplotlib.pyplot as plt
# create a databse
conn=sqlite3.connect("sms-db-app")
# print("databse connected successfully")

# create a table in databse managment system
cur=conn.cursor()
# create a table structure
cur.execute("""
            create table if not exists country(
                cid integer primary key autoincrement,
                cname text,
                created_date text
            )
""")
cur.execute("""
            create table if not exists state(
                sid integer primary key autoincrement,
                sname text,
                created_date text
            )
""")
cur.execute("""
            create table if not exists city(
                ctid integer primary key autoincrement,
                ctname text,
                created_date text
            )
""")
cur.execute("""
            create table if not exists college(
                collegeid integer primary key autoincrement,
                collegename text,
                created_date text
            )
""")
cur.execute("""
            create table if not exists department(
                depid integer primary key autoincrement,
                depname text,
                created_date text
            )
""")
cur.execute("""
            create table if not exists faculty(
                facultyid integer primary key autoincrement,
                fname text,
                fage integer,
                faddress text,
                salary text,
                created_date text
            )
""")
cur.execute("""
            create table if not exists students(
                studentid integer primary key autoincrement,
                studentname text,
                studentage integer,
                studentaddress text,
                cid integer,
                sid integer,
                ctid integer,
                depid integer,
                collegeid integer,
                facultyid integer,
                created_date text,
                studetsattendance integer,
                foreign key(cid) references country(cid),
                foreign key(sid) references state(sid),
                foreign key(ctid) references city(ctid),
                foreign key(depid) references department(depid),
                foreign key(collegeid) references college(collegeid),
                foreign key(facultyid) references faculty(facultyid)
            )
""") 




# print("table created successfully")
# how to add or insert data in tables
# add country data
insertcontry=[
    (1,'india','5/11/2026'),
    (2,'usa','5/11/2026'),
    (3,'china','5/11/2026')
]
cur.executemany("""
                insert or replace into country values(?,?,?)
            """,insertcontry)

# add state data
insertstate=[
    (1,'maharashtra','5/11/2026'),
    (2,'california','5/11/2026'),
    (3,'beijing','5/11/2026')
]
cur.executemany("""
                insert or replace into state values(?,?,?)
            """,insertstate)

# add city data
insertcity=[
    (1,'mumbai','5/11/2026'),
    (2,'los angeles','5/11/2026'),
    (3,'shanghai','5/11/2026')
]
cur.executemany("""
                insert or replace into city values(?,?,?)
            """,insertcity)
# add department data
insertdep=[
    (1,'computer science','5/11/2026'),
    (2,'it','5/11/2026'),
    (3,'datascience','5/11/2026'),
    (4,'dataanalytics','5/11/2026')

]
cur.executemany("""
                insert or replace into department values(?,?,?)
            """,insertdep)

# add faculty data 
insertfac=[
    (1,'dr. smith','45','123 main st','50000','5/11/2026'),
    (2,'dr. johnson','50','456 oak ave','60000','5/11/2026'),
    (3,'dr. williams','40','789 pine rd','55000','5/11/2026'),
    (4,'dr. brown','55','321 elm st','65000','5/11/2026')
]
cur.executemany("""
                insert or replace into faculty values(?,?,?,?,?,?)
            """,insertfac)

# add college data
insertcoll=[
    (1,'marvadi university','5/11/2026'),
    (2,'atmiya university','5/11/2026')
]
cur.executemany("""
                insert or replace into college values(?,?,?)
            """,insertcoll)


# add students data 
insertstudents=[
    (1,'smith','45','123 main st',1,1,1,1,1,1,'5/11/2026',0),
    (2,'johnson','50','456 oak ave',2,2,2,2,2,2,'5/11/2026',1),
    (3,'williams','40','789 pine rd',3,3,3,3,3,3,'5/11/2026',1),
    (4,'brown','55','321 elm st',1,1,1,1,1,1,'5/11/2026',1)
]
cur.executemany("""
                insert or replace into students values(?,?,?,?,?,?,?,?,?,?,?,?)
            """,insertstudents)

print("data sucessfully added")

# display all data or fetch all data
# select="select * from students"
# fetch data via join
select="select studentid,studentname,studentage,studetsattendance,cname,sname,ctname,collegename,depname,fname from students join " \
"country on students.cid=country.cid join " \
"state on students.sid=state.sid join " \
"city on students.ctid=city.ctid join " \
"college on students.collegeid=college.collegeid join " \
"department on students.depid=department.depid join " \
"faculty on students.facultyid=faculty.facultyid"
df=pd.read_sql_query(select,conn)
print(df.to_string(index=False))

# find absent and present
present=(df["studetsattendance"]==1).sum()
absent=(df['studetsattendance']==0).sum()

colors=["green","red"]
values=[present,absent]
labels=["present","absent"]
# data visualised using matplotlib in chart
plt.title("maximum absent student data visualized")
plt.pie(
    values,
    labels=labels,
    colors=["green","red"],
    autopct="%1.1f%%"
)
# generate data in excel
df.to_excel("students_data.xlsx",engine="openpyxl",index="False")
print("data generated in excel succesfully")
plt.show()

# save query
conn.commit()
#close connection
conn.close()



