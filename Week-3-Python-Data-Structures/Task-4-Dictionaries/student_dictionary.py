student = {"name": "Prasann Teradal", "age": 23, "course": "MCA", "city": "Pune"}
print("Original student dictionary:", student)
print("Student name:", student["name"])
print("Course using get():", student.get("course"))
student["email"] = "prasann@example.com"
print("After adding email:", student)
student["city"] = "Mumbai"
print("After updating city:", student)
print("Removed email:", student.pop("email"))
print("After removing email:", student)
print("All keys:", student.keys())
print("All values:", student.values())
print("All key-value pairs:")
for key, value in student.items():
    print(f"{key}: {value}")
print("Number of details:", len(student))
print("Is 'age' a key?", "age" in student)
