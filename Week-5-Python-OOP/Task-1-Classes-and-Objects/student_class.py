class Student:
    def display_details(self):
        print(f"Name: {self.name} | Course: {self.course} | Age: {self.age}")

student1 = Student()
student1.name, student1.course, student1.age = "Aarav", "MCA", 22
student2 = Student()
student2.name, student2.course, student2.age = "Riya", "BCA", 21

student1.display_details()
student2.display_details()
