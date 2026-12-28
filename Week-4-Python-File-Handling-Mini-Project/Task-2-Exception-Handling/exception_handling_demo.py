# Demonstrate common exceptions
try:
    value = int(input("Enter a whole number: "))
    print("You entered:", value)
except ValueError:
    print("Invalid input. Please enter a whole number.")

try:
    a = float(input("Enter numerator: "))
    b = float(input("Enter denominator: "))
    print("Division result:", a / b)
except ValueError:
    print("Invalid input. Enter numeric values.")
except ZeroDivisionError:
    print("Cannot divide by zero.")

try:
    with open("missing_internnova_file.txt", "r", encoding="utf-8") as file:
        print(file.read())
except FileNotFoundError:
    print("File not found. Check its name and location.")
