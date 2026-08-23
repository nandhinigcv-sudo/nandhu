students = []

while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter Student Name: ")
        roll = input("Enter Roll Number: ")
        dept = input("Enter Department: ")

        student = {
            "name": name,
            "roll": roll,
            "dept": dept
        }

        students.append(student)
        print("Student Added Successfully!")

    elif choice == "2":
        if len(students) == 0:
            print("No Students Found.")
        else:
            print("\n===== Student Details =====")
            for s in students:
                print("------------------------")
                print("Name :", s["name"])
                print("Roll :", s["roll"])
                print("Dept :", s["dept"])

    elif choice == "3":
        search_name = input("Enter Student Name to Search: ")

        found = False

        for s in students:
            if s["name"].lower() == search_name.lower():
                print("\nStudent Found")
                print("Name :", s["name"])
                print("Roll :", s["roll"])
                print("Dept :", s["dept"])
                found = True
                break

        if not found:
            print("Student Not Found.")

    elif choice == "4":
        delete_name = input("Enter Student Name to Delete: ")

        found = False

        for s in students:
            if s["name"].lower() == delete_name.lower():
                students.remove(s)
                print("Student Deleted Successfully!")
                found = True
                break

        if not found:
            print("Student Not Found.")

    elif choice == "5":
        print("Thank You!")
        break

    else:
        print("Invalid Choice. Please try again.")
