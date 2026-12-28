# Create, write, read, append and display a text file
name = "internnova_notes.txt"
with open(name, "w", encoding="utf-8") as file:
    file.write("Welcome to InternNova Week 4.\\n")
    file.write("Learning Python file handling.\\n")

print("Initial content:")
with open(name, "r", encoding="utf-8") as file:
    print(file.read())

with open(name, "a", encoding="utf-8") as file:
    file.write("This line was appended later.\\n")

print("Updated content:")
with open(name, "r", encoding="utf-8") as file:
    print(file.read())
