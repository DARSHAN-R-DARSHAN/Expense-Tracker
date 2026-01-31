import json
from datetime import datetime

def show_menu():
    print("\n--- EXPENSE TRACKER ---")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Total Spending")
    print("4. Filter by Category")
    print("5. Delete Expense")
    print("6. Exit")

def load_expenses():
    try:
        with open("expenses.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save_expenses(expenses):
    with open("expenses.json", "w") as f:
        json.dump(expenses, f, indent=4)

def add_expense(expenses):
    amount = float(input("Amount: "))
    category = input("Category (Food, Travel, etc): ")
    note = input("Note: ")

    expense = {
        "amount": amount,
        "category": category,
        "note": note,
        "date": datetime.now().strftime("%Y-%m-%d")
    }

    expenses.append(expense)
    print("✅ Expense added!")

def view_expenses(expenses):
    if not expenses:
        print("No expenses recorded.")
        return

    for i, e in enumerate(expenses):
        print(f"""
{i + 1}.
Date     : {e['date']}
Amount   : ₹{e['amount']}
Category : {e['category']}
Note     : {e['note']}
""")

def total_spending(expenses):
    total = sum(e["amount"] for e in expenses)
    print(f"💸 Total Spending: ₹{total}")

def filter_by_category(expenses):
    category = input("Enter category: ").lower()
    filtered = [e for e in expenses if e["category"].lower() == category]

    if not filtered:
        print("No expenses in this category.")
        return

    for e in filtered:
        print(f"{e['date']} | ₹{e['amount']} | {e['note']}")

def delete_expense(expenses):
    view_expenses(expenses)
    index = int(input("Enter number to delete: ")) - 1
    removed = expenses.pop(index)
    print(f"🗑️ Deleted expense: ₹{removed['amount']} ({removed['category']})")


def main():
    expenses = load_expenses()

    while True:
        show_menu()
        choice = input("Choose option: ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            total_spending(expenses)
        elif choice == "4":
            filter_by_category(expenses)
        elif choice == "5":
            delete_expense(expenses)
        elif choice == "6":
            save_expenses(expenses)
            print("👋 Goodbye!")
            break
        else:
            print("❌ Invalid choice")


if __name__ == "__main__":
    main()

