number = int(input("Enter a positive integer (N): "))

if number <= 0:
    print("Please enter a positive integer greater than zero.")
else:
    print(f"Numbers from 1 to {number} using for loop:")
    for i in range(1, number + 1):
        print(i, end=" ")
    print()

    print(f"Numbers from {number} to 1 using while loop:")
    counter = number
    while counter >= 1:
        print(counter, end=" ")
        counter -= 1
    print()

    print(f"Multiplication table of {number}:")
    for i in range(1, 11):
        print(f"{number} x {i} = {number * i}")
