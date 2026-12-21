numbers_a = {10, 20, 30, 30, 40}
numbers_b = {30, 40, 50, 60}
print("Set A (duplicates removed):", numbers_a)
print("Set B:", numbers_b)
numbers_a.add(70)
print("After adding 70:", numbers_a)
numbers_a.discard(20)
print("After removing 20:", numbers_a)
print("Union:", numbers_a.union(numbers_b))
print("Intersection:", numbers_a.intersection(numbers_b))
print("Difference (A - B):", numbers_a.difference(numbers_b))
print("Is 30 in Set A?", 30 in numbers_a)
