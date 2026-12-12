
import csv
import os
from datetime import datetime

FILE_NAME = "expenses.csv"


def add_expense(amount, category, description):
    """Add an expense to the CSV file."""

    file_exists = os.path.isfile(FILE_NAME) and os.path.getsize(FILE_NAME) > 0

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow(["Date", "Amount", "Category", "Description"])

        date = datetime.now().strftime("%d-%m-%Y")

        writer.writerow([date, amount, category, description])

    print("\nExpense added successfully!")


def view_expenses():
    """Display all recorded expenses."""

    if not os.path.isfile(FILE_NAME):
        print("\nNo expenses recorded yet.")
        return

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.reader(file)
        next(reader, None)

        print("\n----- EXPENSE HISTORY -----")

        found = False

        for row in reader:
            found = True
            print(
                f"Date: {row[0]} | "
                f"Amount: Rs. {row[1]} | "
                f"Category: {row[2]} | "
                f"Description: {row[3]}"
            )

        if not found:
            print("No expenses recorded yet.")


def calculate_total():
    """Calculate the total amount spent."""

    if not os.path.isfile(FILE_NAME):
        print("\nNo expenses recorded yet.")
        return

    total = 0.0

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            total += float(row["Amount"])

    print(f"\nTotal Expenses: Rs. {total:.2f}")


def category_summary():
    """Display total expenses for each category."""

    if not os.path.isfile(FILE_NAME):
        print("\nNo expenses recorded yet.")
        return

    summary = {}

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            category = row["Category"]
            amount = float(row["Amount"])

            if category in summary:
                summary[category] += amount
            else:
                summary[category] = amount

    if not summary:
        print("\nNo expenses recorded yet.")
        return

    print("\n----- CATEGORY-WISE SUMMARY -----")

    for category, total in summary.items():
        print(f"{category}: Rs. {total:.2f}")


def view_expenses_by_date(search_date):
    """Display expenses recorded on a particular date."""

    if not os.path.isfile(FILE_NAME):
        print("\nNo expenses recorded yet.")
        return

    found = False

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)

        print(f"\n----- EXPENSES ON {search_date} -----")

        for row in reader:
            if row["Date"] == search_date:
                found = True
                print(
                    f"Amount: Rs. {row['Amount']} | "
                    f"Category: {row['Category']} | "
                    f"Description: {row['Description']}"
                )

    if not found:
        print("No expenses found for this date.")
