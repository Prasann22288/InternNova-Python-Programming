class Employee:
    def __init__(self, name, role, salary):
        self.name = name
        self.role = role
        self.salary = salary

    def display_details(self):
        print(f"{self.name} | {self.role} | INR {self.salary:,.2f}")

employee1 = Employee("Aman", "Developer", 35000)
employee2 = Employee("Neha", "Designer", 32000)
employee1.display_details()
employee2.display_details()
