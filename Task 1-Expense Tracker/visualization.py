
import matplotlib.pyplot as plt


def generate_pie_chart(category_totals):

    if not category_totals:
        print("No data available for pie chart!")
        return

    categories = list(category_totals.keys())
    amounts = list(category_totals.values())

    plt.figure(figsize=(8, 8))

    plt.pie(
        amounts,
        labels=categories,
        autopct="%1.1f%%",
        startangle=140
    )

    plt.title("Monthly Expense Distribution")
    plt.axis("equal")

    plt.savefig("expense_pie_chart.png")
    plt.show()

    print("Pie chart generated successfully!")
