"""Personal Expense Tracker: a menu-driven CSV-based mini project."""
import csv
from datetime import datetime

FILE_NAME = "expenses.csv"
FIELDS = ["date", "category", "amount", "description"]

def initialise_file():
    try:
        with open(FILE_NAME, "x", newline="", encoding="utf-8") as file:
            csv.DictWriter(file, fieldnames=FIELDS).writeheader()
    except FileExistsError:
        pass
    except OSError as error:
        print("Could not create file:", error)

def load_expenses():
    records = []
    try:
        with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
            for row in csv.DictReader(file):
                try:
                    row["amount"] = float(row["amount"])
                    records.append(row)
                except (ValueError, KeyError):
                    print("Skipped an invalid record.")
    except FileNotFoundError:
        initialise_file()
    except OSError as error:
        print("Could not read file:", error)
    return records

def add_expense():
    category = input("Category (Food/Travel/Bills/Other): ").strip()
    if not category:
        print("Category cannot be empty.")
        return
    try:
        amount = float(input("Amount in INR: "))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
    except ValueError:
        print("Please enter a valid numeric amount.")
        return
    description = input("Description: ").strip()
    record = {"date": datetime.now().strftime("%Y-%m-%d %H:%M"),
              "category": category.title(), "amount": f"{amount:.2f}",
              "description": description}
    try:
        with open(FILE_NAME, "a", newline="", encoding="utf-8") as file:
            csv.DictWriter(file, fieldnames=FIELDS).writerow(record)
        print("Expense saved successfully.")
    except OSError as error:
        print("Could not save expense:", error)

def view_expenses():
    records = load_expenses()
    if not records:
        print("No expenses recorded.")
        return
    total = 0
    print("\\n--- All Expenses ---")
    for index, item in enumerate(records, 1):
        total += item["amount"]
        print(f"{index}. {item['date']} | {item['category']} | "
              f"INR {item['amount']:.2f} | {item['description']}")
    print(f"Total expenses: INR {total:.2f}")

def search_category():
    category = input("Category to search: ").strip().casefold()
    matches = [item for item in load_expenses()
               if item["category"].casefold() == category]
    if not matches:
        print("No matching expenses found.")
    for item in matches:
        print(f"{item['date']} | INR {item['amount']:.2f} | {item['description']}")

def main():
    initialise_file()
    while True:
        print("\\n===== PERSONAL EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Search by Category")
        print("4. Exit")
        choice = input("Choose (1-4): ").strip()
        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            search_category()
        elif choice == "4":
            print("Thank you for using Expense Tracker!")
            break
        else:
            print("Invalid choice. Select 1, 2, 3 or 4.")

if __name__ == "__main__":
    main()
