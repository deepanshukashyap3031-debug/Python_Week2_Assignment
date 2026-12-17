from visualization import generate_pie_chart
from datetime import datetime

from expense_manager import (
    add_expense,
    view_expenses,
    filter_by_category,
    filter_by_date_range,
    monthly_summary,
    display_percentage_breakdown
)

from file_handler import save_expenses, load_expenses


def main():

    expenses = load_expenses()

    while True:

        print("\n" + "=" * 45)
        print("          EXPENSE TRACKER")
        print("=" * 45)

        print("1. Add New Expense")
        print("2. View All Expenses")
        print("3. Filter Expenses by Category")
        print("4. Filter Expenses by Date Range")
        print("5. Monthly Spending Summary")
        print("6. Exit")

        print("=" * 45)

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":

            expense = add_expense()
            expenses.append(expense)
            save_expenses(expenses)

            print("\nExpense saved successfully!")

        elif choice == "2":

            view_expenses(expenses)

        elif choice == "3":

            category = input("Enter category to search: ").strip()

            filtered = filter_by_category(expenses, category)

            view_expenses(filtered)

        elif choice == "4":

            start_date = input("Enter start date (YYYY-MM-DD): ").strip()
            end_date = input("Enter end date (YYYY-MM-DD): ").strip()

            try:
                filtered = filter_by_date_range(
                    expenses, start_date, end_date
                )

                view_expenses(filtered)

            except ValueError:
                print("Invalid date range! Please enter valid dates.")

        elif choice == "5":

            try:
                year = int(input("Enter year (YYYY): "))
                month = int(input("Enter month (1-12): "))

                if month < 1 or month > 12:
                    print("Invalid month! Enter between 1 and 12.")
                    continue

                summary = monthly_summary(expenses, year, month)

                display_percentage_breakdown(summary)
                
                generate_pie_chart(summary)

            except ValueError:
                print("Please enter a valid year and month.")

        elif choice == "6":

            print("\nThank you for using Expense Tracker!")
            print("Application closed successfully.")
            break

        else:

            print("\nInvalid choice! Please select between 1 and 6.")


if __name__ == "__main__":
    main()
