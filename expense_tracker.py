
import csv
import math
from pathlib import Path
from datetime import datetime

# CSV file stored in the same folder as this Python program
FILE_NAME = Path(__file__).parent / "expenses.csv"

FIELDS = ["date", "category", "amount", "note"]


# Initialize CSV file
def initialize_file():
    if not FILE_NAME.exists():
        with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()


# Read expenses from CSV
def load_expenses():
    expenses = []

    with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            expenses.append(row)

    return expenses


# Add a new expense
def add_expense():
    print("\n===== ADD EXPENSE =====")

    expense_date = input("Enter date (YYYY-MM-DD): ").strip()

    try:
        datetime.strptime(expense_date, "%Y-%m-%d")
    except ValueError:
        print("Error: Please enter a valid date.")
        return

    category = input("Enter category: ").strip()

    if not category:
        print("Error: Category cannot be empty.")
        return

    amount_input = input("Enter amount: ").strip()

    if not amount_input:
        print("Error: Amount cannot be empty.")
        return

    try:
        amount = float(amount_input)

        if not math.isfinite(amount) or amount <= 0:
            print("Error: Amount must be a valid positive number.")
            return

    except ValueError:
        print("Error: Please enter a valid numeric amount.")
        return

    note = input("Enter note: ").strip()

    expense = {
        "date": expense_date,
        "category": category,
        "amount": f"{amount:.2f}",
        "note": note
    }

    with open(FILE_NAME, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writerow(expense)

    print("Expense added successfully!")


# View all expenses
def view_expenses():
    expenses = load_expenses()

    print("\n===== ALL EXPENSES =====")

    if not expenses:
        print("No expenses recorded yet.")
        return

    for expense in expenses:
        print(
            f"Date: {expense['date']} | "
            f"Category: {expense['category']} | "
            f"Amount: Rs. {float(expense['amount']):.2f} | "
            f"Note: {expense['note']}"
        )


# Generate monthly summary
def monthly_summary():
    print("\n===== MONTHLY SUMMARY =====")

    month = input("Enter month (YYYY-MM): ").strip()

    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        print("Error: Enter a valid month in YYYY-MM format.")
        return

    expenses = load_expenses()

    monthly_expenses = [
        expense for expense in expenses
        if expense["date"].startswith(month)
    ]

    if not monthly_expenses:
        print("No expenses found for this month.")
        return

    total_spent = 0
    category_totals = {}
    largest_expense = monthly_expenses[0]

    for expense in monthly_expenses:
        amount = float(expense["amount"])
        category = expense["category"]

        total_spent += amount

        if category not in category_totals:
            category_totals[category] = 0

        category_totals[category] += amount

        if amount > float(largest_expense["amount"]):
            largest_expense = expense

    print(f"\nMonth: {month}")
    print(f"Total Spent: Rs. {total_spent:.2f}")

    print("\nCategory Breakdown:")

    for category, total in category_totals.items():
        print(f"{category}: Rs. {total:.2f}")

    print("\nLargest Expense:")
    print(f"Category: {largest_expense['category']}")
    print(f"Amount: Rs. {float(largest_expense['amount']):.2f}")
    print(f"Date: {largest_expense['date']}")
    print(f"Note: {largest_expense['note']}")


# Main menu
def main():
    initialize_file()

    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. Monthly Summary")
        print("3. View All Expenses")
        print("4. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_expense()

        elif choice == "2":
            monthly_summary()

        elif choice == "3":
            view_expenses()

        elif choice == "4":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice. Please enter 1 to 4.")


if __name__ == "__main__":
    main()
