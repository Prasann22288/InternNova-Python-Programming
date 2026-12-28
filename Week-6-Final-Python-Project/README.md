# Student Management System – InternNova Week 6 Final Project

A beginner-friendly command-line Python application to add, view, search, update and delete student records. Data is saved in a CSV file and remains available between program runs.

## Features
- Add student records with automatically generated IDs
- View all students and total record count
- Search by student ID or name
- Update student details
- Delete records with confirmation
- Validate age and handle invalid input
- Persist data in `project_files/students.csv`

## Technologies Used
- Python 3
- CSV file storage
- Python standard library: `csv`, `datetime`, `pathlib`, `abc`

## Python Concepts Used
Variables, data types, input/output, type casting, operators, conditions, loops, functions, lists, dictionaries, file handling, exception handling, classes, objects, constructors, inheritance, method overriding/polymorphism, encapsulation and abstraction.

## Installation / Setup
1. Install Python 3.
2. Download or clone this repository.
3. Open a terminal in the project folder.
4. No external packages are required.

## How to Run
```bash
python3 main.py
```

Choose options 1–6 from the menu. Student records are saved automatically in `project_files/students.csv`.

## GitHub Workflow
```bash
git init
git status
git add .
git commit -m "Add Student Management System"
git branch -M main
git remote add origin YOUR_GITHUB_REPOSITORY_URL
git push -u origin main
```
If the folder is already inside an existing Git repository, do not run `git init` or add a second remote; stage and commit the Week 6 folder from the repository root.

## Future Improvements
- Add a graphical user interface
- Export student reports to PDF or Excel
- Add login and role-based access
- Add course-wise filtering and sorting
- Add automated tests

## Screenshots
Place genuine application and GitHub workflow screenshots in the `screenshots/` folder.
