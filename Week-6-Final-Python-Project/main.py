"""
InternNova Week 6 Final Project
Student Management System
Stores student records in a CSV file.
"""
import csv
from abc import ABC, abstractmethod
from datetime import datetime
from pathlib import Path

DATA_FILE = Path(__file__).parent / "project_files" / "students.csv"
FIELDS = ["student_id", "name", "age", "course", "city", "created_at"]


class Person:
    """Parent class containing details common to people."""

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def describe(self):
        return f"{self.name}, age {self.age}"


class Student(Person):
    """Student inherits common personal details from Person."""

    def __init__(self, student_id, name, age, course, city):
        super().__init__(name, age)
        self.student_id = student_id
        self.course = course
        self.city = city

    def describe(self):
        # Method overriding demonstrates polymorphism.
        return (f"ID: {self.student_id} | {self.name} | Age: {self.age} | "
                f"Course: {self.course} | City: {self.city}")

    def to_dict(self):
        return {
            "student_id": self.student_id,
            "name": self.name,
            "age": self.age,
            "course": self.course,
            "city": self.city,
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }


class RecordStorage(ABC):
    """Abstract interface for saving and loading student records."""

    @abstractmethod
    def load_records(self):
        pass

    @abstractmethod
    def save_records(self, records):
        pass


class CSVStorage(RecordStorage):
    """Concrete CSV implementation of RecordStorage."""

    def __init__(self, file_path):
        self.file_path = Path(file_path)
        self.file_path.parent.mkdir(parents=True, exist_ok=True)
        if not self.file_path.exists():
            self.save_records([])

    def load_records(self):
        try:
            with self.file_path.open("r", newline="", encoding="utf-8") as file:
                return list(csv.DictReader(file))
        except FileNotFoundError:
            self.save_records([])
            return []
        except OSError as error:
            print("Could not read student data:", error)
            return []

    def save_records(self, records):
        try:
            with self.file_path.open("w", newline="", encoding="utf-8") as file:
                writer = csv.DictWriter(file, fieldnames=FIELDS)
                writer.writeheader()
                writer.writerows(records)
        except OSError as error:
            print("Could not save student data:", error)


class StudentManagementSystem:
    """Application logic for adding, viewing, searching and managing students."""

    def __init__(self, storage):
        self.__storage = storage  # Encapsulated storage dependency.
        self.__students = self.__storage.load_records()

    def _next_id(self):
        numbers = []
        for item in self.__students:
            try:
                numbers.append(int(item["student_id"].replace("STU", "")))
            except (ValueError, KeyError):
                continue
        return f"STU{(max(numbers, default=0) + 1):03d}"

    @staticmethod
    def _read_age():
        while True:
            try:
                age = int(input("Age: "))
                if 3 <= age <= 100:
                    return age
                print("Enter an age between 3 and 100.")
            except ValueError:
                print("Invalid age. Please enter a whole number.")

    def add_student(self):
        print("\n--- Add Student ---")
        name = input("Full name: ").strip()
        course = input("Course: ").strip()
        city = input("City: ").strip()
        if not name or not course or not city:
            print("Name, course and city cannot be empty.")
            return
        age = self._read_age()
        student = Student(self._next_id(), name, age, course, city)
        self.__students.append(student.to_dict())
        self.__storage.save_records(self.__students)
        print("Student added successfully. Assigned ID:", student.student_id)

    def view_students(self):
        print("\n--- Student Records ---")
        if not self.__students:
            print("No student records found.")
            return
        # Polymorphic describe() is used to format Student instances.
        for row in self.__students:
            student = Student(row["student_id"], row["name"], int(row["age"]),
                              row["course"], row["city"])
            print(student.describe())
        print("Total students:", len(self.__students))

    def search_student(self):
        query = input("Enter student ID or name: ").strip().casefold()
        matches = [row for row in self.__students
                   if query == row["student_id"].casefold()
                   or query in row["name"].casefold()]
        if not matches:
            print("No matching student found.")
            return
        for row in matches:
            print(" | ".join(f"{key}: {row[key]}" for key in FIELDS[:-1]))

    def update_student(self):
        student_id = input("Enter student ID to update: ").strip().upper()
        for row in self.__students:
            if row["student_id"].upper() == student_id:
                print("Press Enter to keep the existing value.")
                name = input(f"Name [{row['name']}]: ").strip()
                course = input(f"Course [{row['course']}]: ").strip()
                city = input(f"City [{row['city']}]: ").strip()
                age_text = input(f"Age [{row['age']}]: ").strip()
                if name:
                    row["name"] = name
                if course:
                    row["course"] = course
                if city:
                    row["city"] = city
                if age_text:
                    try:
                        age = int(age_text)
                        if not 3 <= age <= 100:
                            raise ValueError
                        row["age"] = str(age)
                    except ValueError:
                        print("Invalid age. Update cancelled.")
                        return
                self.__storage.save_records(self.__students)
                print("Student record updated.")
                return
        print("Student ID not found.")

    def delete_student(self):
        student_id = input("Enter student ID to delete: ").strip().upper()
        for index, row in enumerate(self.__students):
            if row["student_id"].upper() == student_id:
                confirm = input(f"Delete {row['name']}? (y/n): ").strip().lower()
                if confirm == "y":
                    del self.__students[index]
                    self.__storage.save_records(self.__students)
                    print("Student record deleted.")
                else:
                    print("Delete cancelled.")
                return
        print("Student ID not found.")

    def run(self):
        actions = {
            "1": self.add_student,
            "2": self.view_students,
            "3": self.search_student,
            "4": self.update_student,
            "5": self.delete_student
        }
        while True:
            print("\n====== STUDENT MANAGEMENT SYSTEM ======")
            print("1. Add Student")
            print("2. View All Students")
            print("3. Search Student")
            print("4. Update Student")
            print("5. Delete Student")
            print("6. Exit")
            choice = input("Choose an option (1-6): ").strip()
            if choice == "6":
                print("Thank you for using Student Management System.")
                break
            action = actions.get(choice)
            if action:
                action()
            else:
                print("Invalid menu choice. Select 1 to 6.")


def main():
    storage = CSVStorage(DATA_FILE)
    app = StudentManagementSystem(storage)
    app.run()


if __name__ == "__main__":
    main()
