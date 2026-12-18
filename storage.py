import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

EXPENSE_FILE = os.path.join(BASE_DIR, "expenses.json")
STUDENT_FILE = os.path.join(BASE_DIR, "student_data.json")

def save_expenses(expenses):
    with open(EXPENSE_FILE, "w") as file:
        json.dump(expenses, file, indent=4)

def load_expenses():
    if not os.path.exists(EXPENSE_FILE):
        return []

    try:
        with open(EXPENSE_FILE, "r") as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError):
        print("Could not load expense records.")
        return []

def save_student_data(name, monthly_budget):
    student_data = {
        "name": name,
        "monthly_budget": monthly_budget
    }

    with open(STUDENT_FILE, "w") as file:
        json.dump(student_data, file, indent=4)

def load_student_data():
    if not os.path.exists(STUDENT_FILE):
        return None

    try:
        with open(STUDENT_FILE, "r") as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError):
        print("Could not load student information.")
        return None
