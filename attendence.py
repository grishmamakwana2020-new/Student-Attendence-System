students = []
def show_menu():
    print("\n===== STUDENT ATTENDANCE SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Mark Attendance of student")
    print("4. View Attendance of student")
    print("5. Exit")




def add_student():
    name = input("Enter student name: ")
    if name in students:
        print("Student already added in the list!")
    else:
        students.append(name)
        print("Student added successfully!")

def view_students():
    if len(students) == 0:
        print("No students found!")
    else:
        print("Student List:")
        for i in range(len(students)):
            print(i + 1, ".", students[i])

attendance = {}
def mark_attendance():
    name = input("Enter student name: ")

    if name in students:
        status = input("Enter Present or Absent: ")

        if status == "Present":
            attendance[name] = status
            print("Attendance marked successfully!")

        elif status == "Absent":
            attendance[name] = status
            print("Attendance marked successfully!")

        else:
            print("Invalid attendance status!")

    else:
        print("Student not found!")

def view_attendance():
    if len(attendance) == 0:
        print("No attendance records found!")
    else:
        print("Attendance Records:")
        for name, status in attendance.items():
            print(name, "-", status)

while True:
    show_menu()

    choice = input("Enter your choice: ")
    

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        mark_attendance()

    elif choice == "4":
        view_attendance()

    elif choice == "5":
        print("Thank you for using Attendance System!")
        break

    else:
        print("Invalid choice! Please try again.")