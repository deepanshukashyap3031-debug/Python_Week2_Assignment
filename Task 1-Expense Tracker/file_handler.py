
import csv
from pathlib import Path
from expense import Expense


# CSV file location
FILE_PATH = Path(__file__).parent / "expenses.csv"

# CSV column names
FIELDNAMES = ["amount", "category", "description", "date"]


# Save expenses into CSV file
def save_expenses(expenses):

    with open(FILE_PATH, "w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writeheader()

        for expense in expenses:
            writer.writerow({
                "amount": expense.amount,
                "category": expense.category,
                "description": expense.description,
                "date": expense.date
            })


# Load expenses from CSV file
def load_expenses():

    expenses = []

    if not FILE_PATH.exists():
        return expenses

    with open(FILE_PATH, "r", newline="", encoding="utf-8") as file:

        reader = csv.DictReader(file)

        for row in reader:
            try:
                expense = Expense(
                    amount=float(row["amount"]),
                    category=row["category"],
                    description=row["description"],
                    date=row["date"]
                )

                expenses.append(expense)

            except (ValueError, KeyError):
                continue

    return expenses
