print("Student Management System")
ch = 0
students = []
while ch!=6:

    print("1.Add Student\n2. View All Students\n3. Search Student\n4. Update Student Marks\n5. Delete Student\n6. Exit")
    ch = int(input("enter your choice:"))
    
    if ch==1:
        stid = int(input("enter the student id:"))
        exists = True
        while exists:
            exists = False
            for i in students:
                if i["studentId"] == stid:
                    print("This id already exist , enter another id!")
                    stid = int(input("enter the student id:"))
                    exists = True
                    break
        name = input("enter the student name:")
        age = int(input("enter the student age:"))
        marks = int(input("enter the student marks:"))
        student = {"studentId" : stid, "Name" : name, "Age" : age, "Marks": marks}
        students.append(student)
    elif ch==2:
        print("View all student Records")
        if len(students)==0:
            print("No student records")
        for i in students:
            print("student id:", i["studentId"])
            print("name is:", i["Name"])
            print("Age is:", i["Age"])
            print("Mark is:", i["Marks"])
            
    elif ch==3:
        searchid = int(input("enter the id of the student to search for:"))
        found = False
        for i in students:
            if searchid == i["studentId"]:
                found = True
                print("student id:", i["studentId"])
                print("name is:", i["Name"])
                print("Age is:", i["Age"])
                print("Mark is:", i["Marks"])
                break
        if found == False:
            print("student not found!")
            
    elif ch==4:
        searchid = int(input("enter the id of the student:"))
        found = False
        for i in students:
            if searchid == i["studentId"]:
                found = True
                print("name is:", i["Name"])
                print("Mark is:", i["Marks"])
                new_marks = int(input("enter the new marks:"))
                i["Marks"] = new_marks
                print("Successfully updated the new marks")
                break
        if found == False:
                    print("student not found!")
                
    elif ch==5:
        searchid = int(input("enter the id of the student:"))
        found = False
        for i in students:
            if searchid == i["studentId"]:
                found = True
                print("name is:", i["Name"])
                students.remove(i)
                print("Removed the student successfully")
                break
        if found == False:
            print("Student not found to be deleted!")
            
    elif ch==6:
        print("Exiting....")
        break
    
        
                
        
        
                
            
        
            
            

        
        