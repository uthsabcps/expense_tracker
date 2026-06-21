"""
Task: Expense Tracker System

This program allows users to manage expenses including amount, date, description & category.

Features:
- Add Expense
_ View All Expenses
_ Search Expense
_ Delete Expense
- Calculate Total Expense
_ Exit
"""

__author__ = "UTHSAB CHANDRA PAUL SAJIB"


# Import libraries
from dataclasses import dataclass
from enum import Enum


class Category(Enum):
    """
    Represents the categories of expenses.
    """
    FOOD = "Food"
    RENT = "Rent"
    TRANSPORT = "Transport"
    SHOPPING = "Shopping"


@dataclass
class Expense:
    """
    Stores expense information.
    """
    amount: float # Total expenses in dollars ($)
    date: str # Expense date
    description: str # Expense description
    category: Category # Expense category


expenses: list[Expense] = [] # Stores all expense objects


def add_expense(amount: float, date: str, description: str, category: Category):
    """
    Add an expense.

    Args:
         amount: float # Total expenses in dollars ($)
         date: str # Expense date
         description: str # Expense description
         category: Category # Expense category

    Returns: None
    """
    expense = Expense(amount, date, description, category)
    expenses.append(expense)

    print("Added expense successfully")


def view_expenses():
    """
    Displays all expenses.

    Args: None
    Returns: None
    """
    if not expenses:
        print("No expenses found")
        return

    for expense in expenses:
        print(f"Amount: {expense.amount}")
        print(f"Date: {expense.date}")
        print(f"Description: {expense.description}")
        print(f"Category: {expense.category.value}")


def search_expenses():
    """
    Search for expenses.

    Args: None
    Returns: None
    """
    search = input("Enter search term: ")

    found = False

    for expense in expenses:
        if search.lower() in expense.description.lower():
            print("Found expense")
            print(f"Amount: {expense.amount}")
            print(f"Date: {expense.date}")
            print(f"Description: {expense.description}")
            print(f"Category: {expense.category.value}")

            found = True

    if not found:
        print("No expenses found")


def delete_expense():
    """
    Delete an expense.

    Args: None
    Returns: None
    """
    title = input("Enter expense title: ")

    for expense in expenses:
        if expense.description.lower() == title.lower():
            expenses.remove(expense)
            print("Deleted expense")
            return

    print("No expense found")


def calculate_total_expense():
    """
    Calculates total expense.

    Args: None
    Returns: None
    """
    total: float #Stores total expenses

    total = 0.0

    for expense in expenses:
        total += expense.amount

    print(f"Total expense: {total}")


def main():
    """
    Main Menu-driven Program
    """
    choice: str

    while True:

        print("\n===== Expense Tracker System =====")
        print("\n1. Add Expense")
        print("2. View All Expenses")
        print("3. Search Expense")
        print("4. Delete Expense")
        print("5. Calculate Total Expense")
        print("6. Exit")

        choice = input("Enter your choice: ")

        match choice:
            case "1":
                amount = float(input("Enter amount in dollars ($): "))
                date = input("Enter expense date: ")
                description = input("Enter expense description: ")
                category = input("Enter expense category [Food/Rent/Transport/Shopping]: ")

                category = Category[category.upper()]
                add_expense(amount, date, description, category)

            case "2":
                view_expenses()

            case "3":
                search_expenses()

            case "4":
                delete_expense()

            case"5":
                calculate_total_expense()

            case"6":
                print("Goodbye!!!")
                
                break

            case _:
                print("Invalid choice")


if __name__ == "__main__":
    main()









