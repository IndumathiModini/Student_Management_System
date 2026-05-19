def menu():
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

import sqlite3
def add_student():
    name = input("Enter student name: ")
    age = int(input("Enter age: "))
    branch = input("Enter branch: ")
    marks = float(input("Enter marks: "))

    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO students(name, age, branch, marks) VALUES (?, ?, ?, ?)",
        (name, age, branch, marks)
    )

    conn.commit()
    conn.close()

    print("Student added successfully!")

def view_students():
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    print("\n===== STUDENT RECORDS =====")

    if not students:
        print("No records found!")

    else:
        for student in students:
            print(f"""
ID      : {student[0]}
Name    : {student[1]}
Age     : {student[2]}
Branch  : {student[3]}
Marks   : {student[4]}
-----------------------------
""")

    conn.close()

def search_student():
    name = input("Enter student name to search: ")

    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE name=?",
        (name,)
    )

    result = cursor.fetchall()

    if result:
        print(result)
    else:
        print("Student not found!")

    conn.close()

def delete_student():
    student_id = int(input("Enter student ID to delete: "))

    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id=?",
        (student_id,)
    )

    conn.commit()
    conn.close()

    print("Student deleted successfully!")

def update_student():
    try:
        name = input("Enter student name: ")
        age = int(input("Enter age: "))
        branch = input("Enter branch: ")
        marks = float(input("Enter marks: "))

        conn = sqlite3.connect("students.db")
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO students(name, age, branch, marks) VALUES (?, ?, ?, ?)",
            (name, age, branch, marks)
        )

        conn.commit()
        conn.close()

        print("Student added successfully!")

    except ValueError:
        print("Invalid input! Please enter correct values.")

while True:
    menu()

    choice = input("Enter your choice: ")

    if choice == '1':
        add_student()

    elif choice == '2':
        view_students()

    elif choice == '3':
        search_student()

    elif choice == '4':
        update_student()

    elif choice == '5':
        delete_student()

    elif choice == '6':
        print("Exiting program...")
        break

    else:
        print("Invalid choice!")