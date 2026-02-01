import Data

print("Welcome to Student Data Management System")
print("********Selection Menue*********")



while True:
    print("Select\n1: Insert Data\n2: Download Data\n3: Recheck Data\n4: Delete Data\n5: Exit")
    choice=int(input("Enter your choice: "))
    if choice==1:
       Data.insert_data()
    elif choice==2:
        Data.download()
    elif choice==3:
        Data.Recheck()
    elif choice==4:
        Data.delete_data()
    elif choice==5:
        print("Exiting Program")
        break
    else:
        print("Invalid Choice,Please try again")
        