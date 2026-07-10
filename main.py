import json
def load_students():
    try:
        with open("students.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
def save_students(students):
    with open("students.json", "w") as file:
        json.dump(students, file, indent=4)
def enter_marks():
    students = load_students()
    search_id = int(input("Enter student Roll number: "))
    for student in students:
        if student["id"] == search_id:
            marks = {}
            num = int(input("Enter number of subjects: "))
            for i in range(num):
                subject = input(f"Enter name of subject {i + 1}: ")
                mark = int(input(f"Enter marks for {subject}: "))
                while mark < 0 or mark > 100:
                    print("Invalid Input")
                    mark = int(input("Enter marks again: "))
                marks[subject] = mark
            student["marks"] = marks
            save_students(students)
            print("Marks saved successfully")
            return
    print("Student not found")
def add_students():
    students = load_students()
    student_id = int(input("Enter student roll number: "))
    for student in students:
        if student["id"] == student_id:
            print("Student with this ID already exists")
            return
    student_name = input("Enter name of student: ")
    while True:
        try:
            student_age = int(input("Enter age of student: "))
            if student_age > 0:
                break
            print("Age must be positive")
        except ValueError:
            print("Please enter a valid number")
    student_course = input("Enter course opted by student: ")
    student = {
        "id": student_id,
        "name": student_name,
        "age": student_age,
        "course": student_course,
        "marks": {}
    }
    students.append(student)
    save_students(students)
    print("Student added successfully")
def view_students():
    students = load_students()
    if len(students) == 0:
        print("No students found")
        return
    for student in students:
        print("-" * 30)
        print(f"ID: {student['id']}")
        print(f"Name: {student['name']}")
        print(f"Age: {student['age']}")
        print(f"Course: {student['course']}")
        for subject, mark in student['marks'].items():
            print(f"{subject}: {mark}")
def search_students():
    students = load_students()
    student_id = int(input("Enter student roll number: "))
    for student in students:
        if student["id"] == student_id:
            print("-" * 30)
            print(f"ID: {student['id']}")
            print(f"Name: {student['name']}")
            print(f"Age: {student['age']}")
            print(f"Course: {student['course']}")
            for subject, mark in student["marks"].items():
                print(f"{subject}: {mark}")
            return
    print("Student not found")
def remove_students():
    students = load_students()
    student_id = int(input("Enter student roll number: "))
    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            save_students(students)
            print("Student removed successfully")
            return
    print("Student not found")
def update_students():
    students = load_students()
    try:
        student_id = int(input("Enter student roll number: "))
        if student_id <= 0:
            print("Invalid ID")
            return
    except ValueError:
            print("Invalid ID")
            return
    for student in students:
        if student["id"] == student_id:
            print("Information of student:")
            print("-" * 30)
            print(f"ID: {student['id']}")
            print(f"Name: {student['name']}")
            print(f"Age: {student['age']}")
            print(f"Course: {student['course']}")
            print("-" * 30)
            print("1. Student name")
            print("2. Student age")
            print("3. Student course")
            try:
                change = int(input("Enter what do you want to change: "))
            except ValueError:
                print("Invalid Input")
                return
            if change == 1:
                new_name = input("Enter new name: ")
                student["name"] = new_name
                save_students(students)
                print("Student updated successfully")
            elif change == 2:
                while True:
                    try:
                        new_age = int(input("Enter new age of student: "))
                        if new_age > 0:
                            student["age"] = new_age
                            break
                        print("Age must be positive")
                    except ValueError:
                        print("Please enter a valid number")
                save_students(students)
                print("Student updated successfully")
            elif change == 3:
                new_course = input("Enter new course: ")
                student["course"] = new_course
                save_students(students)
                print("Student updated successfully")
            else:
                print("Invalid choice")
            return
    print("Student not found")
def generate_report_card():
    students = load_students()
    try:
        student_id = int(input("Enter student roll number: "))
        if student_id <= 0:
            print("Invalid ID")
            return
    except ValueError:
            print("Invalid ID")
            return
    for student in students:
        if student["id"] == student_id:
            print("=" * 35)
            print("STUDENT REPORT CARD")
            print("=" * 35)
            print(f"NAME: {student['name']}")
            print(f"ID: {student['id']}")
            print(f"AGE: {student['age']}")
            print(f"COURSE: {student['course']}")
            print("-" * 14, "MARKS", "-" * 14)
            if len(student["marks"]) == 0:
                print("No marks available for this student")
                return
            for subject, mark in student["marks"].items():
                print(f"{subject}: {mark}")
            print("-" * 35)
            mark_list = list(student["marks"].values())
            print(f"Total Marks: {sum(mark_list)}")
            average = (sum(mark_list)/len(mark_list))
            print(f"Average marks: {average}")
            print(f"Highest mark: {max(mark_list)}")
            print(f"Lowest mark: {min(mark_list)}")
            if average >= 90:
                grade = "A"
            elif average >= 75:
                grade = "B"
            elif average >= 60:
                grade = "C"
            elif average >= 50:
                grade = "D"
            else:
                grade = "F"
            print(f"Grade: {grade}")
            if average >= 33:
                result = "PASS"
            else:
                result = "FAIL"
            print(f"Result: {result}")
            print("=" * 35)
while True:
    print("\n===== Student Management System =====")
    print("1. Add student")
    print("2. View Students")
    print("3. Search Students")
    print("4. Update students")
    print("5. Enter marks")
    print("6. Generate Report card")
    print("7. Delete Student")
    print("8. Exit")
    try:
        select = int(input("Enter feature number you want to use: "))
    except ValueError:
        print("Please enter a valid number")
        continue
    if select < 1 or select > 8:
        print("Invalid choice")
        continue
    if select == 1:
        add_students()
    elif select == 2:
        view_students()
    elif select == 3:
        search_students()
    elif select == 4:
        update_students()
    elif select == 5:
        enter_marks()
    elif select == 6:
        generate_report_card()
    elif select == 7:
        remove_students()
    elif select == 8:
        print("Thank you for using Student Management System")
        break