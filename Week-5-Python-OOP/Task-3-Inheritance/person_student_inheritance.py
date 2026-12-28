class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"My name is {self.name} and I am {self.age} years old.")

class Student(Person):
    def __init__(self, name, age, course, student_id):
        super().__init__(name, age)
        self.course = course
        self.student_id = student_id

    def show_details(self):
        self.introduce()
        print(f"Course: {self.course}")
        print(f"Student ID: {self.student_id}")

student = Student("Pranav", 23, "MCA", "IN2025")
student.show_details()
