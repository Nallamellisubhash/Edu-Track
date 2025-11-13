from db_config import get_connection
from datetime import date

db = get_connection()
cursor = db.cursor()

def add_student():
    name = input("Enter student name: ")
    email = input("Enter email: ")
    dept = input("Enter department: ")
    cursor.execute("INSERT INTO students (name, email, department) VALUES (%s, %s, %s)", (name, email, dept))
    db.commit()
    print("✅ Student added.\n")

def add_course():
    name = input("Enter course name: ")
    instructor = input("Enter instructor name: ")
    credits = int(input("Enter credits: "))
    cursor.execute("INSERT INTO courses (course_name, instructor, credits) VALUES (%s, %s, %s)", (name, instructor, credits))
    db.commit()
    print("✅ Course added.\n")

def enroll_student():
    student_id = int(input("Enter student ID: "))
    course_id = int(input("Enter course ID: "))

    # Validate student
    cursor.execute("SELECT * FROM students WHERE student_id = %s", (student_id,))
    if cursor.fetchone() is None:
        print("❌ Student ID not found.\n")
        return

    # Validate course
    cursor.execute("SELECT * FROM courses WHERE course_id = %s", (course_id,))
    if cursor.fetchone() is None:
        print("❌ Course ID not found.\n")
        return

    cursor.execute("INSERT INTO enrollments (student_id, course_id, enrollment_date) VALUES (%s, %s, %s)", 
                   (student_id, course_id, date.today()))
    db.commit()
    print("✅ Student enrolled.\n")

def view_enrollments():
    cursor.execute("""
        SELECT s.name, c.course_name, e.enrollment_date
        FROM enrollments e
        JOIN students s ON e.student_id = s.student_id
        JOIN courses c ON e.course_id = c.course_id
    """)
    results = cursor.fetchall()
    print("\n📚 Enrollments:")
    for row in results:
        print(f"Student: {row[0]}, Course: {row[1]}, Date: {row[2]}")
    print()

def view_students():
    cursor.execute("SELECT student_id, name, email, department FROM students")
    results = cursor.fetchall()
    print("\n👨‍🎓 Students:")
    for row in results:
        print(f"ID: {row[0]}, Name: {row[1]}, Email: {row[2]}, Dept: {row[3]}")
    print()

def view_courses():
    cursor.execute("SELECT course_id, course_name, instructor, credits FROM courses")
    results = cursor.fetchall()
    print("\n📘 Courses:")
    for row in results:
        print(f"ID: {row[0]}, Name: {row[1]}, Instructor: {row[2]}, Credits: {row[3]}")
    print()

def menu():
    while True:
        print("📚 EduTrack – Main Menu")
        print("1. Add Student")
        print("2. Add Course")
        print("3. Enroll Student")
        print("4. View Enrollments")
        print("5. View Students")
        print("6. View Courses")
        print("7. Exit")

        choice = input("Choose: ")
        if choice == '1':
            add_student()
        elif choice == '2':
            add_course()
        elif choice == '3':
            enroll_student()
        elif choice == '4':
            view_enrollments()
        elif choice == '5':
            view_students()
        elif choice == '6':
            view_courses()
        elif choice == '7':
            print("👋 Exiting EduTrack.")
            break
        else:
            print("❌ Invalid option.\n")

menu()
