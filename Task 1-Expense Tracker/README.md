# Expense Tracker – Python Project

## 1. Project Overview

The Expense Tracker is a Python-based application designed to manage daily expenses, organize spending categories, and generate monthly spending summaries.

It provides a simple command-line interface (CLI) that allows users to add, view, filter, and analyze their expenses efficiently.

## 2. Features

- Add new expenses with amount, category, description, and date.
- View all expense records in a formatted table.
- Filter expenses by category.
- Filter expenses by date range.
- Generate monthly spending summaries.
- Calculate category-wise spending percentages.
- Save and load expense records using CSV files.
- Generate a pie chart using Matplotlib.
- Validate user inputs and handle invalid entries.

## 3. Technologies Used

- Python 3.x
- CSV Module
- Dataclasses
- Datetime
- Collections (defaultdict)
- Matplotlib
- Pathlib

## 4. Project Structure

```text
Task_1_Expense_Tracker/
│
├── expense.py
├── file_handler.py
├── expense_manager.py
├── main.py
├── visualization.py
├── expenses.csv
├── expense_pie_chart.png
└── README.md
```

## 5. Installation

**Step 1:** Install Python 3.x.

**Step 2:** Install Matplotlib.

```bash
pip install matplotlib
```

## 6. How to Run

Open the project folder in VS Code.

Open the terminal and execute:

```bash
python main.py
```

## 7. Application Menu

The application provides the following options:

1. Add New Expense
2. View All Expenses
3. Filter Expenses by Category
4. Filter Expenses by Date Range
5. Monthly Spending Summary
6. Exit

## 8. Data Storage

All expense records are stored in `expenses.csv`.

The CSV file contains the following fields:

- Amount
- Category
- Description
- Date

## 9. Visualization

The application uses Matplotlib to generate a pie chart showing the monthly expense distribution across different categories.

The generated chart is saved as:

`expense_pie_chart.png`

## 10. Conclusion

The Expense Tracker project demonstrates the practical implementation of Python functions, file handling, data validation, CSV operations, date filtering, monthly calculations, and data visualization.

It provides an organized and efficient way to manage daily expenses.