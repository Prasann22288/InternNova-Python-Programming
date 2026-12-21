import math
import random
from datetime import datetime

number = 81
print("Square root of", number, "is", math.sqrt(number))
print("Factorial of 5 is", math.factorial(5))

random_number = random.randint(1, 100)
print("Random number between 1 and 100:", random_number)

current_time = datetime.now()
print("Current date and time:", current_time.strftime("%d-%m-%Y %H:%M:%S"))
print("Today's date:", current_time.strftime("%A, %d %B %Y"))
