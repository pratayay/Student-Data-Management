import mysql.connector as sql
import datetime
import os

con = sql.connect(
    host="localhost",
    user="root",
    password="12345",
    database="imr"
)

cur=con.cursor()

def check(x):
    cur.execute("Select roll_no from Student_data where roll_no=%s",(x,))
    if cur.fetchone():
        return True
    else:
        return False


def download():
    now=datetime.datetime.now()
    x=int(input("Enter Roll number: "))
    
    if check(x)==True:
        pass
    else:
        print("Roll Number does not exist\nExiting")
        return
    
    query=("""
                Select * from Student_data
                where roll_no=%s
                """)
    cur.execute(query,(x,))
    i=cur.fetchall()

    filepath=(f"d:/Personal/Student/Data/Download_of_{str(x)}.txt")

    if os.path.exists(filepath):
        print("File alredy downloaded")
        return
    
    with open(f"d:/Personal/Student/Data/Download_of_{str(x)}.txt","w") as File:
         File.write(f"{i} {now}")
    print("Data Downloaded Successfully")

def insert_data():
    now=datetime.datetime.now()
    roll_no=int(input("Enter roll_no: "))

    if check(roll_no)==True:
        print("Roll number already exists\nExiting")
        return
    else:
        pass
    
    # cur.execute("Select roll_no from Student_data")
    # no=cur.fetchall()
    # for r in no:
    #      if roll_no==r[0]:
    #        print("Roll number already exists\nExiting")
    #        return
         
    Name=input("Enter the Name: ")
    Branch=input("Enter the Branch: ")
    C=float(input("Enter C Marks: "))
    Cpp=float(input("Enter C++ Marks: "))
    Python=float(input("Enter Python Marks: "))
    Total=C+Cpp+Python
    Per=str(round((Total/3),2))+"%"

    sql1="Insert Into Student_data(roll_no,Name,Branch,c,`C++`,Python,Total,Total_Percentage) values (%s,%s,%s,%s,%s,%s,%s,%s)"
    values=(roll_no,Name,Branch,C,Cpp,Python,Total,Per)

    cur.execute(sql1,values)
    con.commit()

    with open(f'd:/Personal/Student/Data/Data_inserted_at_{str(roll_no)}.txt',"w") as File:
          File.write(f"{roll_no} {Branch} {C} {Cpp} {Python} {Total} {Per} {now}")

    
    print("Data Inserted Successfully")

def delete_data():
    x=int(input("Enter roll_no to delete: "))
    if check(x)==False:
        print("Roll no does not exists\nExiting")
        return
    sql1="Delete from Student_data where roll_no=%s"

    cur.execute(sql1,(x,))
    con.commit()
    print(f"Roll_no {x} Record Removed Successfully")

def Recheck():
    x=int(input("Enter the roll_no to update: "))
    if check(x)==False:
        print("Roll_no Does NOt Exists\nExiting")
        return
    else:
        pass
    Sub=input("Enter the Subject to update(c/C++/Python): ")
    Updated_marks=int(input("Enter the Updated Marks: "))
    sql1=(f"Update Student_data set `{Sub}`=%s where roll_no=%s")
    values=(Updated_marks,x)

    cur.execute(sql1,values)
    con.commit()

    print(f"Roll_no:{x}, Subject:{Sub} Marks Updated Succesfully")

