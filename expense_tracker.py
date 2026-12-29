import json
import os
from datetime import datetime

DATA_FILE = "expenses.json"

def load_expenses():
    # if the file doesn't exist yet, just return an empty list
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        # file is corrupted or unreadable, start fresh
        print("Warning: could not read read data file. Starting with empty list.")
        return []


def save_expenses(expenses):
    with open(DATA_FILE, "w") as f:
        json.dump(expenses, f, indent=2)


def add_expense(expenses):
    print("\n--- Add Expense ---")
    name = input("What did you spend on? ").strip()
    if not name:
        print("Name can't be empty.")
        return


    try:
        amount = float(input("Amount: "))
        if amount <= 0:
            print("Amount must be positive.")
            return
    except ValueError:
        print("That's not a valid number.")
        return 


    category = input("Category (food/transport/books/other): ").strip().lower()
    if not category:
        category = "other"


    expense = {
        "name": name,
        "amount": amount,
        "category": category,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M")
    }
    expenses.append(expense)
    save_expenses(expenses)
    print(f"Added:{name} - {amount}")


def view_expenses(expenses):
    print("\n--- All Expenses ---")
    if not expenses:
        print("No expenses recorded yet.")
        return
    
    # just simple formatting, nothing fancy
    print(f"{'Date':<18}{'Name':<20}{'Category':<12}{'Amount':>10}")
    print("-" * 60)
    for e in expenses:
        print(f"{e['date']:<18}{e['name']:<20}{e['category']:<12}{e['amount']:>10.2f}")


def show_total(expenses):
    print("\n--- Total ---")
    if not expenses:
        print("Nothing to total.")
        return 

    total = sum(e["amount"] for e in expenses)
    print(f"Total spent: {total:.2f}")

    # breakdown by category
    by_cat = {}
    for e in expenses:
        cat = e["category"]
        by_cat[cat] = by_cat.get(cat, 0) + e["amount"]

    print("\nBy category:")
    for cat, amt in by_cat.items():
        print(f" {cat}: {amt:.2f}")


def delete_expense(expenses):
    print("\n--- Delete Expense ---")
    if not expenses:
        print("Nothing to delete.")
        return

    # show them with an index so user can pick
    for i, e in enumerate(expenses, start=1):
        print(f"{i}. {e['name']} - {e['amount']} ({e['date']})")


    try:
        idx = int(input("Enter number to delete: "))
    except ValueError:
        print("Invalid input.")
        return

    if 1 <= idx <= len(expenses):
        removed = expenses.pop(idx - 1)
        save_expenses(expenses)
        print(f"Deleted: {removed['name']}")
    else:
        print("That number isn't in the list.")


def main():
    expenses = load_expenses()

    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1. Add expense")
        print("2. View expenses")
        print("3. Show total")
        print("4. Delete expense")
        print("5. Quit")


        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            show_total(expenses)
        elif choice == "4":
            delete_expense(expenses)
        elif choice == "5":
            print("Bye!")
            break 
        else:
            print("Not a valid option, try again.")


if __name__ == "__main__":
    main()