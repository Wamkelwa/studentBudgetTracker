
from datetime import date, datetime
from math import isfinite

CATEGORIES = [
    "Food",
    "Transport",
    "Accommodation",
    "Entertainment",
    "Education",
    "Personal Care",
    "Shopping",
    "Other"
]

def get_valid_amount(prompt):
    while True:
        try:
            amount = float(input(prompt))

            if isfinite(amount) and amount > 0:
                return amount

            print("Amount must be greater than zero.")

        except ValueError:
            print("Please enter a valid number.")

def select_category():
    print("\nExpense Categories:")

    for number, category in enumerate(CATEGORIES, start=1):
        print(f"{number}. {category}")

    while True:
        try:
            choice = int(input("Choose a category: "))

            if 1 <= choice <= len(CATEGORIES):
                return CATEGORIES[choice - 1]

            print("Invalid category number.")

        except ValueError:
            print("Please enter a number.")

def add_expense(expenses):
    print("\n--- Add Expense ---")

    description = input("Expense description: ").strip()

    while not description:
        print("Description cannot be empty.")
        description = input("Expense description: ").strip()

    category = select_category()
    amount = get_valid_amount("Enter amount (R): ")

    expense = {
        "description": description,
        "category": category,
        "amount": amount,
        "date": date.today().isoformat()
    }

    expenses.append(expense)

    print("\nExpense added successfully!")

def view_expenses(expenses):
    print("\n--- Your Expenses ---")

    if not expenses:
        print("No expenses recorded yet.")
        return

    for number, expense in enumerate(expenses, start=1):
        print(f"\n{number}. {expense['description']}")
        print(f"Category: {expense['category']}")
        print(f"Amount: R{expense['amount']:.2f}")
        print(f"Date: {expense['date']}")

    print(f"\nTotal spent: R{total_expenses(expenses):.2f}")

def edit_expense(expenses):
    if not expenses:
        print("\nNo expenses available to edit.")
        return

    view_expenses(expenses)

    try:
        choice = int(input("\nEnter expense number to edit: "))

        if not 1 <= choice <= len(expenses):
            print("Invalid expense number.")
            return

        expense = expenses[choice - 1]

        new_description = input(
            "New description (Enter to keep current): "
        ).strip()

        if new_description:
            expense["description"] = new_description

        print("\nSelect a new category:")
        expense["category"] = select_category()

        expense["amount"] = get_valid_amount(
            "Enter new amount (R): "
        )

        print("\nExpense updated successfully!")

    except ValueError:
        print("Please enter a valid number.")

def delete_expense(expenses):
    if not expenses:
        print("\nNo expenses available to delete.")
        return

    view_expenses(expenses)

    try:
        choice = int(input("\nEnter expense number to delete: "))

        if not 1 <= choice <= len(expenses):
            print("Invalid expense number.")
            return

        confirmation = input(
            "Are you sure? (yes/no): "
        ).strip().lower()

        if confirmation == "yes":
            removed = expenses.pop(choice - 1)
            print(f"{removed['description']} deleted successfully!")
        else:
            print("Deletion cancelled.")

    except ValueError:
        print("Please enter a valid number.")

def total_expenses(expenses):
    return sum(expense["amount"] for expense in expenses)

def category_summary(expenses):
    print("\n--- Category Summary ---")

    if not expenses:
        print("No expenses recorded yet.")
        return

    summary = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        summary[category] = summary.get(category, 0) + amount

    for category, total in summary.items():
        print(f"{category}: R{total:.2f}")

    print(f"\nOverall spending: R{total_expenses(expenses):.2f}")

def filter_expenses_by_month(expenses, month, year):
    filtered = []

    for expense in expenses:
        try:
            expense_date = datetime.strptime(
                expense["date"], "%Y-%m-%d"
            )

            if expense_date.month == month and expense_date.year == year:
                filtered.append(expense)

        except (ValueError, KeyError):
            continue

    return filtered