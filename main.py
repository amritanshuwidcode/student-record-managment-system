students = {}

while True:
    print('\nStudent Management System')
    print('1. Add Student')
    print('2. View Students')
    print('3. Search Students')
    print('4. Update Marks')
    print('5. Delete Student')
    print('6. Show Unique Marks') 
    print('7. exit ')   

    choice = input('Enter your choice: ')

    if choice == '1':
         roll = input('Enter Roll No: ')

         if roll in students:
             print('Student already exists.')
         else:
             name = input('Enter Name: ')
             age = int(input('Enter Age: '))
             marks = int(input('Enter Marks: '))
             course = input('Enter Course: ')
        
             students[roll] = {
                'name': name,
                'age': age,   
                'marks': marks,
                'course': course
            }
             print('Student added successfully.')

    elif choice == "2":

        if len(students) == 0:
            print("No student found.")

        else:
            for roll, data in students.items():

                print("--------------------")
                print("Roll:", roll)

                for key, value in data.items():
                    print(key, ":", value)

    elif choice == "3":

        roll = input("Enter Roll No: ")

        if roll in students:
            print(students[roll])
        else:
            print("Student not found.")              
    
    elif choice == "3":

        roll = input("Enter Roll No: ")

        if roll in students:
            print(students[roll])
        else:
            print("Student not found.")

    elif choice == "4":

        roll = input("Enter Roll No: ")

        if roll in students:
            marks = int(input("Enter New Marks: "))
            students[roll]["Marks"] = marks
            print("Marks Updated.")
        else:
            print("Student not found.")

    elif choice == "5":

        roll = input("Enter Roll No: ")

        if roll in students:
            del students[roll]
            print("Student Deleted.")
        else:
            print("Student not found.")

    elif choice == "6":

        courses = set()

        for data in students.values():
            courses.add(data["Course"])

        print("Unique Courses:", courses)

    elif choice == "7":
        print("Thank You!")
        break

    else:
        print("Invalid Choice")