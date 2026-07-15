students = {}

while True:
    print("\n========== STUDENT MANAGEMENT SYSTEM ==========")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":

        roll = input("Enter Roll Number: ")

        if roll in students:
            print("Student already exists!")
            continue

        name = input("Enter Name: ")

        m1 = int(input("Subject 1 Marks: "))
        m2 = int(input("Subject 2 Marks: "))
        m3 = int(input("Subject 3 Marks: "))

        total = m1 + m2 + m3
        percentage = total / 3

        if percentage >= 90:
            grade = "A+"
        elif percentage >= 75:
            grade = "A"
        elif percentage >= 60:
            grade = "B"
        elif percentage >= 50:
            grade = "C"
        else:
            grade = "Fail"

        students[roll] = {
            "Name": name,
            "Marks": [m1, m2, m3],
            "Total": total,
            "Percentage": round(percentage,2),
            "Grade": grade
        }

        print("\nStudent Added Successfully!")

    elif choice == "2":

        if len(students) == 0:
            print("No Records Found.")
        else:
            print("\n------ Student Records ------")

            for roll, data in students.items():

                print("\nRoll No :", roll)
                print("Name :", data["Name"])
                print("Marks :", data["Marks"])
                print("Total :", data["Total"])
                print("Percentage :", data["Percentage"])
                print("Grade :", data["Grade"])

    elif choice == "3":

        roll = input("Enter Roll Number: ")

        if roll in students:
            data = students[roll]

            print("\nStudent Found")
            print("Name :", data["Name"])
            print("Marks :", data["Marks"])
            print("Total :", data["Total"])
            print("Percentage :", data["Percentage"])
            print("Grade :", data["Grade"])
        else:
            print("Student Not Found.")

    elif choice == "4":

        roll = input("Enter Roll Number: ")

        if roll in students:

            name = input("New Name: ")

            m1 = int(input("Subject 1 Marks: "))
            m2 = int(input("Subject 2 Marks: "))
            m3 = int(input("Subject 3 Marks: "))

            total = m1 + m2 + m3
            percentage = total / 3

            if percentage >= 90:
                grade = "A+"
            elif percentage >= 75:
                grade = "A"
            elif percentage >= 60:
                grade = "B"
            elif percentage >= 50:
                grade = "C"
            else:
                grade = "Fail"

            students[roll] = {
                "Name": name,
                "Marks": [m1,m2,m3],
                "Total": total,
                "Percentage": round(percentage,2),
                "Grade": grade
            }

            print("Record Updated Successfully!")

        else:
            print("Student Not Found.")

    elif choice == "5":

        roll = input("Enter Roll Number: ")

        if roll in students:
            del students[roll]
            print("Record Deleted Successfully.")
        else:
            print("Student Not Found.")

    elif choice == "6":
        print("\nThank You!")
        break

    else:
        print("Invalid Choice")
