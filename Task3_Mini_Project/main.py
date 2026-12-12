from datetime import datetime
from expense_manager import (
    add_expense,
    view_expenses,
    calculate_total,
    category_summary,
    view_expenses_by_date
)


def display_menu():
    """Display the main menu of the application."""

    print("\n================================")
    print("       SIMPLE EXPENSE TRACKER")
    print("================================")
    print("1. Add New Expense")
    print("2. View All Expenses")
    print("3. Calculate Total Expenses")
    print("4. Category-wise Summary")
    print("5. View Expenses by Date")
    print("6. Exit")
    print("================================")


def get_valid_amount():
    """Accept and validate the expense amount."""

    while True:
        try:
            amount = float(input("Enter expense amount (Rs.): "))

            if amount <= 0:
                print("Amount must be greater than zero.")
            else:
                return amount

        except ValueError:
            print("Invalid input! Please enter a numeric amount.")


def add_new_expense():
    """Collect expense details and save them."""

    print("\n----- ADD NEW EXPENSE -----")

    amount = get_valid_amount()

    category = input("Enter category (Food/Travel/Shopping etc.): ").strip()
    if not category:
        print("Category cannot be empty.")
        return

    description = input("Enter expense description: ").strip()
    if not description:
        print("Description cannot be empty.")
        return

    add_expense(amount, category.title(), description)


def main():
    """Run the Expense Tracker application."""

    print("\nWelcome to Simple Expense Tracker!")

    while True:
        display_menu()

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_new_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            calculate_total()

        elif choice == "4":
            category_summary()

        elif choice == "5":
            search_date = input(
                "Enter date (DD-MM-YYYY): "
            ).strip()

            try:
                datetime.strptime(search_date, "%d-%m-%Y")
                view_expenses_by_date(search_date)

            except ValueError:
                print("Invalid date! Please use DD-MM-YYYY format.")

        elif choice == "6":
            print("\nThank you for using Simple Expense Tracker!")
            print("Have a great day!")
            break

        else:
            print("\nInvalid choice! Please select between 1 and 6.")


if __name__ == "__main__":
    main()
