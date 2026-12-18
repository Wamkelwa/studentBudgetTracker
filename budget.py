def calculate_remaining_budget(monthly_budget, expenses):
    total_spent = sum(
        expense["amount"] for expense in expenses
    )

    return monthly_budget - total_spent

def calculate_budget_usage(monthly_budget, expenses):
    total_spent = sum(
        expense["amount"] for expense in expenses
    )

    if monthly_budget <= 0:
        return 0

    return (total_spent / monthly_budget) * 100

def check_budget_status(monthly_budget, expenses):
    remaining = calculate_remaining_budget(
        monthly_budget, expenses
    )

    if remaining < 0:
        return "Over budget"

    elif remaining == 0:
        return "Budget fully used"

    return "Within budget"