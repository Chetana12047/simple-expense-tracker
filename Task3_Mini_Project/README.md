# Simple Expense Tracker

## 1. Project Overview

The **Simple Expense Tracker** is a menu-driven Python application developed to help users record, manage, and track their daily expenses.

The application allows users to add new expenses, view their expense history, calculate total expenses, generate category-wise summaries, and search expenses by date.

All expense records are stored in a CSV file, allowing the data to remain available even after the program is closed.

## 2. Problem Statement

Managing daily expenses manually can be difficult, especially when users need to keep track of multiple transactions and calculate their total spending.

This project aims to develop a simple and user-friendly expense tracking application using Python. It provides an organized way to record expenses, categorize transactions, calculate spending totals, and retrieve expense records whenever required.

## 3. Objectives

- To develop a simple application for managing daily expenses.
- To store expense details systematically using a CSV file.
- To calculate total expenses automatically.
- To generate category-wise expense summaries.
- To retrieve expenses based on a specific date.
- To implement basic input validation and error handling.

## 4. Features

1. **Add New Expense:** Enter the expense amount, category, and description.
2. **View All Expenses:** Display all previously recorded expenses.
3. **Calculate Total Expenses:** Calculate the total amount spent.
4. **Category-wise Summary:** Display expenses grouped by category.
5. **View Expenses by Date:** Search and display expenses for a selected date.
6. **Input Validation:** Handle invalid menu choices, incorrect amounts, and invalid dates.
7. **CSV Data Storage:** Save expense records in a CSV file for future access.
8. **Exit:** Close the application safely.

## 5. Technologies Used

- **Programming Language:** Python
- **IDE:** Visual Studio Code
- **Data Storage:** CSV (Comma-Separated Values)
- **Version Control:** Git and GitHub

## 6. Python Concepts Used

The project demonstrates the following fundamental Python concepts:

- **Variables:** Used to store expense amounts, categories, descriptions, dates, and user choices.
- **Data Types:** Uses strings, floating-point numbers, and dictionaries to manage expense information.
- **Strings:** Used for user input, descriptions, formatting, and displaying expense information.
- **Conditional Statements:** Uses `if`, `elif`, and `else` to handle menu selections and validation.
- **Loops:** Used to repeatedly display the menu and process user operations.
- **Functions:** Separate functions are used to organize expense-related operations.
- **Modules:** The application is organized into separate Python files to improve code modularity and reusability.
- **File Handling:** Used to read and write expense records.
- **CSV Module:** Used to manage structured expense data.
- **Exception Handling:** Used to handle invalid inputs and prevent unexpected program termination.

## 7. Project Structure

```text
Task3_Mini_Project/
│
├── main.py
├── expense_manager.py
├── expenses.csv
├── README.md
└── Outputs/
    ├── 01_Initial_Program_Execution.png
    ├── 02_CSV_Data_Storage.png
    ├── 03_View_All_Expenses.png
    ├── 04_Total_Expense_Calculation.png
    ├── 05_Category_Wise_Summary.png
    ├── 06_Date_Wise_Expense_Search.png
    ├── 07_Invalid_Menu_Choice.png
    ├── 08_Invalid_Amount_Input.png
    ├── 09_Invalid_Date_Input.png
    └── 10_Exit_Functionality.png
```

## 8. Description of Files

- **main.py:** Contains the main program execution and menu-driven interface.
- **expense_manager.py:** Contains the functions responsible for managing expense operations.
- **expenses.csv:** Stores the expense records, including date, amount, category, and description.
- **README.md:** Provides project documentation, features, instructions, and sample outputs.
- **Outputs:** Contains screenshots demonstrating the execution and functionality of the application.

## 9. How to Run the Project

**Step 1:** Install Python on your system.

**Step 2:** Open the project folder in Visual Studio Code.

**Step 3:** Open the terminal in the project directory.

**Step 4:** Execute the following command:

```bash
python3 main.py
```

**Step 5:** Select an option from the displayed menu and follow the instructions.

## 10. Sample Input and Output

### A. Adding a New Expense

**Sample Input:**

```text
Enter your choice (1-6): 1

Enter expense amount (Rs.): 250
Enter category (Food/Travel/Shopping etc.): Food
Enter expense description: Lunch
```

**Sample Output:**

```text
Expense added successfully!
```

### B. Viewing All Expenses

**Sample Input:**

```text
Enter your choice (1-6): 2
```

**Sample Output:**

```text
----- EXPENSE HISTORY -----

Date: 12-12-2026 | Amount: Rs. 250.0 | Category: Food | Description: Lunch
Date: 12-12-2026 | Amount: Rs. 100.0 | Category: Travel | Description: bus fair
```

### C. Calculating Total Expenses

**Sample Input:**

```text
Enter your choice (1-6): 3
```

**Sample Output:**

```text
Total Expenses: Rs. 350.00
```

### D. Category-wise Summary

**Sample Input:**

```text
Enter your choice (1-6): 4
```

**Sample Output:**

```text
----- CATEGORY-WISE SUMMARY -----

Food: Rs. 250.00
Travel: Rs. 100.00
```

### E. Viewing Expenses by Date

**Sample Input:**

```text
Enter your choice (1-6): 5
Enter date (DD-MM-YYYY): 12-12-2026
```

**Sample Output:**

```text
----- EXPENSES ON 12-12-2026 -----

Amount: Rs. 250.0 | Category: Food | Description: Lunch
Amount: Rs. 100.0 | Category: Travel | Description: bus fair
```

### F. Invalid Input Handling

The application validates user inputs and displays appropriate error messages for invalid menu choices, amounts, and dates.

**Sample Output:**

```text
Invalid choice! Please select between 1 and 6.

Invalid input! Please enter a numeric amount.

Invalid date! Please use DD-MM-YYYY format.
```

## 11. Conclusion

The Simple Expense Tracker project demonstrates the practical implementation of fundamental Python programming concepts through a real-world application.

It provides an organized way to record expenses, calculate total spending, generate category-wise summaries, and retrieve transactions by date.

The project also demonstrates modular programming, CSV file handling, input validation, and basic exception handling.

Through this project, practical experience was gained in developing, testing, and organizing a Python application.
