from datetime import datetime
from budget import (
    calculate_remaining_budget,
    calculate_budget_usage,
    check_budget_status
)

from expenses import (
    filter_expenses_by_month,
    total_expenses
)

def generate_report(name, monthly_budget, expenses):
    while True:
        try:
            month = int(input("Enter month (1-12): "))
            year = int(input("Enter year (e.g. 2026): "))

            if 1 <= month <= 12 and year >= 2000:
                break

            print("Please enter a valid month and year.")

        except ValueError:
            print("Please enter numbers only.")

    monthly_expenses = filter_expenses_by_month(
        expenses, month, year
    )

    total_spent = total_expenses(monthly_expenses)

    remaining = calculate_remaining_budget(
        monthly_budget, monthly_expenses
    )

    usage = calculate_budget_usage(
        monthly_budget, monthly_expenses
    )

    status = check_budget_status(
        monthly_budget, monthly_expenses
    )

    month_name = datetime(2000, month, 1).strftime("%B")

    print("\n" + "=" * 40)
    print("       MONTHLY FINANCIAL REPORT")
    print("=" * 40)

    print(f"Student: {name}")
    print(f"Period: {month_name} {year}")
    print(f"Monthly budget: R{monthly_budget:.2f}")
    print(f"Total expenses: R{total_spent:.2f}")
    print(f"Remaining budget: R{remaining:.2f}")
    print(f"Budget usage: {usage:.1f}%")
    print(f"Budget status: {status}")

    print("\n--- CATEGORY BREAKDOWN ---")

    if not monthly_expenses:
        print("No expenses recorded for this month.")

    else:
        summary = {}

        for expense in monthly_expenses:
            category = expense["category"]
            amount = expense["amount"]

            summary[category] = (
                summary.get(category, 0) + amount
            )

        for category, amount in summary.items():
            print(f"{category}: R{amount:.2f}")

    print("=" * 40)