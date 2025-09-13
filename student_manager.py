# Students Management Program
# Written in a casual student style 😎
# This program lets you add, show, edit, delete students
# and also shows stats like min, max, and average grades

students = []

# Try loading existing students from file
try:
    with open("students.txt", "r") as file:
        for line in file:
            name, age, grade = line.strip().split(",")
            students.append({"Name": name, "Age": int(age), "Grade": float(grade)})
except FileNotFoundError:
    # No file yet, start with empty list
    students = []

while True:
    # Main menu
    print("\n--- Students Management Menu ---")
    print("1. Add New Student")
    print("2. Show All Students")
    print("3. Edit a Student")
    print("4. Delete a Student")
    print("5. Statistics (Min, Max, Average Grade)")
    print("0. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "0":
        print("Program Ended. Bye!")
        break

    # Add student
    elif choice == "1":
        name = input("Enter Student's Name: ")
        age = int(input("Enter Student's Age: "))
        grade = float(input("Enter Student's Grade: "))

        students.append({"Name": name, "Age": age, "Grade": grade})
        # Save to file
        with open("students.txt", "a") as file:
            file.write(f"{name},{age},{grade}\n")
        print(f"{name} added successfully!")

    # Show all students
    elif choice == "2":
        if not students:
            print("No students yet...")
        else:
            for i, student in enumerate(students, start=1):
                print(f"{i}. Name: {student['Name']}, Age: {student['Age']}, Grade: {student['Grade']}")

    # Edit student
    elif choice == "3":
        if not students:
            print("No students to edit...")
        else:
            for i, student in enumerate(students, start=1):
                print(f"{i}. Name: {student['Name']}, Age: {student['Age']}, Grade: {student['Grade']}")

            try:
                num = int(input("Enter Student number to edit: "))
                if 1 <= num <= len(students):
                    student = students[num - 1]
                    new_name = input(f"New name ({student['Name']}): ") or student['Name']
                    new_age = input(f"New age ({student['Age']}): ") or student['Age']
                    new_grade = input(f"New grade ({student['Grade']}): ") or student['Grade']

                    student['Name'] = new_name
                    student['Age'] = int(new_age)
                    student['Grade'] = float(new_grade)

                    # Update file
                    with open("students.txt", "w") as file:
                        for s in students:
                            file.write(f"{s['Name']},{s['Age']},{s['Grade']}\n")
                    print("Student updated successfully!")
                else:
                    print("Invalid student number!")
            except ValueError:
                print("Please enter a valid number!")

    # Delete student
    elif choice == "4":
        if not students:
            print("No students to delete...")
        else:
            for i, student in enumerate(students, start=1):
                print(f"{i}. Name: {student['Name']}, Age: {student['Age']}, Grade: {student['Grade']}")
            try:
                num = int(input("Enter Student number to delete: "))
                if 1 <= num <= len(students):
                    removed = students.pop(num - 1)
                    # Update file
                    with open("students.txt", "w") as file:
                        for s in students:
                            file.write(f"{s['Name']},{s['Age']},{s['Grade']}\n")
                    print(f"{removed['Name']} deleted successfully!")
                else:
                    print("Invalid student number!")
            except ValueError:
                print("Please enter a valid number!")

    # Show stats
    elif choice == "5":
        if not students:
            print("No students yet...")
        else:
            grades = [s['Grade'] for s in students]
            print(f"Max Grade: {max(grades)}")
            print(f"Min Grade: {min(grades)}")
            print(f"Average Grade: {sum(grades)/len(grades):.2f}")

    else:
        print("Invalid choice, try again!")
