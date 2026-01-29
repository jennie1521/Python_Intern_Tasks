#STUDENT MANAGEMENT SYSTEM

students=[]

while True:
    print("\n*** STUDENT MANAGEMENT SYSTEM ***")
    print("1.ADD STUDENT")
    print("2.VIEW STUDENT")
    print("3.UPDATE STUDENT")
    print("4.SEARCH STUDENT")
    print("5.DELETE STUDENT")
    print("6.EXIT")

    choice=input("Enter your choice:")

    if choice=="1":
        roll=input("Enter roll number:")
        name=input("Enter name:")
        grade=input("Enter grade:")

        student={
            "roll":roll,
            "name":name,
            "grade":grade
        }

        students.append(student)
        print("STUDENT ADDED SUCCESSFULLY")

    elif choice=="2":
        if not students:
            print("No student found")
        else:
            print("\nRoll\tName\tGrade")
            print("-"*20)
            for s in students:
                print(s["roll"],"\t",s["name"],"\t",s["grade"])

    elif choice=="3":
        roll=input("Enter roll number for update:")
        found=False

        for s in students:
            if s["roll"]==roll:
                s["name"]=input("Enter new name:")
                s["grade"]=input("Enter new grade:")
                print("STUDENT RECORD UPDATED SUCCESSFULLY")
                found=True
                break
            if not found:
                print("STUDENT NOT FOUND")

    elif choice=="4":
        roll=input("Enter roll number to check:")
        found=False
        for s in students:
            if s["roll"]==roll:
                print("STUDENT FOUND",s)
                found=True
                break
            if not found:
                print("STUDENT NOT FOUND")

    elif choice=="5":
        roll=input("Enter roll number to delete record:")
        found=False
        for s in students:
            if s["roll"]==roll:
                students.remove(s)
                print("STUDENT RECORD DELETED SUCCESSFULLY.")
                break
            if not found:
                print("ROLL NUMBER RECORD NOT FOUND")

    elif choice=="6":
        print("EXIT SYSTEM.")
        break

    else:
        print("INVALID.TRY AGAIN.")
