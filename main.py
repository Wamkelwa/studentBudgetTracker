
from expenses import (
    add_expense,
    view_expenses,
    edit_expense,
    delete_expense,
    total_expenses,
    category_summary
)

from storage import (
    save_expenses,
    load_expenses,
    save_student_data,
    load_student_data
)

from reports import generate_report

def get_budget():
    while True:
        try:
            budget = float(input("Enter your monthly budget (R): "))

            if budget > 0:
                return budget

            print("Budget must be greater than zero.")

        except ValueError:
            print("Please enter a valid amount.")

def main():
    print("==============================")
    print("     STUDENT BUDGET TRACKER")
    print("==============================")

    student_data = load_student_data()

    if student_data:
        name = student_data["name"]
        monthly_budget = student_data["monthly_budget"]

        print(f"\nWelcome back, {name}!")
        print(f"Your saved budget is R{monthly_budget:.2f}")

    else:
        name = input("Enter your name: ").strip()

        while not name:
            name = input("Please enter your name: ").strip()

        monthly_budget = get_budget()

        save_student_data(name, monthly_budget)

    expenses = load_expenses()

    while True:
        print("\n========== MAIN MENU ==========")
        print("1. View budget")
        print("2. Add expense")
        print("3. View expenses")
        print("4. Edit expense")
        print("5. Delete expense")
        print("6. Category summary")
        print("7. Exit")
        print("8. Generate monthly report")

        choice = input("\nChoose an option: ")

        if choice == "1":
            spent = total_expenses(expenses)
            remaining = monthly_budget - spent

            print(f"\nStudent: {name}")
            print(f"Monthly budget: R{monthly_budget:.2f}")
            print(f"Total spent: R{spent:.2f}")
            print(f"Remaining budget: R{remaining:.2f}")

        elif choice == "2":
            add_expense(expenses)
            save_expenses(expenses)

        elif choice == "3":
            view_expenses(expenses)

        elif choice == "4":
            edit_expense(expenses)
            save_expenses(expenses)

        elif choice == "5":
            delete_expense(expenses)
            save_expenses(expenses)

        elif choice == "6":
            category_summary(expenses)

        elif choice == "7":
            save_expenses(expenses)
            save_student_data(name, monthly_budget)
            print(f"\nGoodbye, {name}!")
            break

        elif choice == "8":
            generate_report(name, monthly_budget, expenses)

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()