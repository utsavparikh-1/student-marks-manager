# Student Management System

A beginner-friendly Python project that helps manage student records using JSON file storage.

## Features

* Add new students
* View all students
* Search students by roll number
* Update student information
* Delete students
* Enter subject-wise marks
* Generate report cards
* Store data permanently using JSON

## Technologies Used

* Python 3
* JSON for data storage

## Project Structure

```text
student-management-system/
│
├── main.py
├── students.json
└── README.md
```

## Student Data Format

Each student is stored in the following format:

```json
{
    "id": ,
    "name": "",
    "age": ,
    "course": "",
    "marks": {
        "Maths": ,
        "Physics": 
    }
}
```

## How to Run

1. Clone the repository:

```bash
git clone <repository-url>
```

2. Move into the project folder:

```bash
cd student-management-system
```

3. Run the program:

```bash
python main.py
```

## Menu Options

```text
1. Add Student
2. View Students
3. Search Student
4. Update Student
5. Enter Marks
6. Generate Report Card
7. Delete Student
8. Exit
```

## Sample Report Card

```text
===================================
        STUDENT REPORT CARD
===================================

NAME: 
ID: 
AGE: 
COURSE: 

------------ MARKS ------------

Maths: 
Physics: 
Chemistry:

--------------------------------

Total Marks: 
Average Marks: 
Highest Mark: 
Lowest Mark: 

Grade: A/B/C/D
Result: PASS/FAIL

===================================
```

## Learning Outcomes

This project helped me practice:

* Functions
* Loops
* Dictionaries
* Lists
* File Handling
* JSON Operations
* Input Validation
* CRUD Operations
* Basic Project Structure

## Future Improvements

* Student ranking system
* Percentage calculation
* Export report cards to files
* GUI version using Tkinter
* Database integration with SQLite
* Subject editing and deletion

## Author

Utsav Parikh

Built as a Python learning project to gain hands-on experience with real-world programming concepts.
