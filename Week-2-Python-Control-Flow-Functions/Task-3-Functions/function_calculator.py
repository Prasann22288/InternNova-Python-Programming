def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b

def modulus(a, b):
    if b == 0:
        return "Cannot calculate modulus by zero"
    return a % b

first = float(input("Enter the first number: "))
second = float(input("Enter the second number: "))

print("\nCalculator Results")
print("Addition:", add(first, second))
print("Subtraction:", subtract(first, second))
print("Multiplication:", multiply(first, second))
print("Division:", divide(first, second))
print("Modulus:", modulus(first, second))
