
from datetime import datetime
from expense import Expense


def add_expense():

    print("\n========== ADD NEW EXPENSE ==========")

    # Get and validate amount
    while True:
        try:
            amount = float(input("Enter amount: ₹"))

            if amount <= 0:
                print("Error: Amount must be greater than zero.")
                continue

            break

        except ValueError:
            print("Error: Please enter a valid numeric amount.")

    # Get and validate category
    while True:
        category = input("Enter category: ").strip()

        if category:
            break

        print("Error: Category cannot be empty.")

    # Get description
    while True:
        description = input("Enter description: ").strip()

        if description:
            break

        print("Error: Description cannot be empty.")

    # Get and validate date
    while True:
        date = input("Enter date (YYYY-MM-DD): ").strip()

        try:
            datetime.strptime(date, "%Y-%m-%d")
            break

        except ValueError:
            print("Error: Enter date in YYYY-MM-DD format.")

    # Create expense object
    expense = Expense(
        amount=amount,
        category=category,
        description=description,
        date=date
    )

    print("\nExpense details entered successfully!")

    return expense

def view_expenses(expenses):

    print("\n" + "=" * 85)
    print("                      EXPENSE RECORDS")
    print("=" * 85)

    if not expenses:
        print("No expenses found!")
        return

    # Display table header
    print(
        f"{'No.':<5}"
        f"{'Amount (₹)':<15}"
        f"{'Category':<18}"
        f"{'Description':<27}"
        f"{'Date':<15}"
    )

    print("-" * 85)

    # Display expense records
    for index, expense in enumerate(expenses, start=1):

        print(
            f"{index:<5}"
            f"{expense.amount:<15.2f}"
            f"{expense.category:<18}"
            f"{expense.description:<27}"
            f"{expense.date:<15}"
        )

    print("=" * 85)
    print(f"Total Records: {len(expenses)}")

def filter_by_category(expenses, category):

    filtered_expenses = [
        expense for expense in expenses
        if expense.category.lower() == category.lower()
    ]

    return filtered_expenses


def filter_by_date_range(expenses, start_date, end_date):

    from datetime import datetime

    start = datetime.strptime(start_date, "%Y-%m-%d").date()
    end = datetime.strptime(end_date, "%Y-%m-%d").date()

    if start > end:
        raise ValueError("Start date cannot be after end date.")

    filtered_expenses = []

    for expense in expenses:

        expense_date = datetime.strptime(
            expense.date, "%Y-%m-%d"
        ).date()

        if start <= expense_date <= end:
            filtered_expenses.append(expense)

    return filtered_expenses

from collections import defaultdict
from datetime import datetime


def monthly_summary(expenses, year, month):

    category_totals = defaultdict(float)

    for expense in expenses:

        expense_date = datetime.strptime(
            expense.date, "%Y-%m-%d"
        )

        if expense_date.year == year and expense_date.month == month:

            category_totals[expense.category] += expense.amount

    return category_totals

def display_percentage_breakdown(category_totals):

    print("\n========== SPENDING PERCENTAGE BREAKDOWN ==========")

    total_spending = sum(category_totals.values())

    if total_spending == 0:
        print("No spending data available!")
        return

    print(f"\nTotal Spending: ₹{total_spending:.2f}")

    print("-" * 55)
    print(f"{'Category':<20}{'Amount (₹)':<18}{'Percentage':<15}")
    print("-" * 55)

    for category, amount in category_totals.items():

        percentage = (amount / total_spending) * 100

        print(
            f"{category:<20}"
            f"{amount:<18.2f}"
            f"{percentage:.2f}%"
        )

    print("-" * 55)
    
