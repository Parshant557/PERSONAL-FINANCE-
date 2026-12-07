# utils/calculations.py

from datetime import datetime, timedelta
from database.database import get_transactions


# ---------------------------------
# Get Summary
# ---------------------------------
def calculate_summary(user_id):
    """
    Returns:
        Total Income
        Total Expense
        Balance
    """

    transactions = get_transactions(user_id)

    income = 0
    expense = 0

    for transaction in transactions:

        if transaction["type"] == "Income":
            income += transaction["amount"]

        elif transaction["type"] == "Expense":
            expense += transaction["amount"]

    balance = income - expense

    return {
        "income": income,
        "expense": expense,
        "balance": balance
    }


# ---------------------------------
# Monthly Summary
# ---------------------------------
def monthly_summary(user_id):

    transactions = get_transactions(user_id)

    current_month = datetime.now().strftime("%Y-%m")

    income = 0
    expense = 0

    for transaction in transactions:

        if transaction["date"].startswith(current_month):

            if transaction["type"] == "Income":
                income += transaction["amount"]

            else:
                expense += transaction["amount"]

    return income, expense


# ---------------------------------
# Last 30 Days
# ---------------------------------
def last_30_days(user_id):

    transactions = get_transactions(user_id)

    start_date = datetime.now() - timedelta(days=30)

    income = 0
    expense = 0

    for transaction in transactions:

        transaction_date = datetime.strptime(
            transaction["date"],
            "%Y-%m-%d"
        )

        if transaction_date >= start_date:

            if transaction["type"] == "Income":
                income += transaction["amount"]

            else:
                expense += transaction["amount"]

    return income, expense


# ---------------------------------
# Last 2 Months
# ---------------------------------
def last_2_months(user_id):

    transactions = get_transactions(user_id)

    start_date = datetime.now() - timedelta(days=60)

    income = 0
    expense = 0

    for transaction in transactions:

        transaction_date = datetime.strptime(
            transaction["date"],
            "%Y-%m-%d"
        )

        if transaction_date >= start_date:

            if transaction["type"] == "Income":
                income += transaction["amount"]

            else:
                expense += transaction["amount"]

    return income, expense


# ---------------------------------
# Last 1 Year
# ---------------------------------
def last_1_year(user_id):

    transactions = get_transactions(user_id)

    start_date = datetime.now() - timedelta(days=365)

    income = 0
    expense = 0

    for transaction in transactions:

        transaction_date = datetime.strptime(
            transaction["date"],
            "%Y-%m-%d"
        )

        if transaction_date >= start_date:

            if transaction["type"] == "Income":
                income += transaction["amount"]

            else:
                expense += transaction["amount"]

    return income, expense


# ---------------------------------
# Savings
# ---------------------------------
def calculate_savings(user_id):

    summary = calculate_summary(user_id)

    return summary["balance"]


# ---------------------------------
# Today's Expense
# ---------------------------------
def today_expense(user_id):

    transactions = get_transactions(user_id)

    today = datetime.now().strftime("%Y-%m-%d")

    total = 0

    for transaction in transactions:

        if (
            transaction["type"] == "Expense"
            and transaction["date"] == today
        ):
            total += transaction["amount"]

    return total


# ---------------------------------
# Expense by Category
# ---------------------------------
def expense_by_category(user_id):

    transactions = get_transactions(user_id)

    categories = {}

    for transaction in transactions:

        if transaction["type"] == "Expense":

            category = transaction["category"]

            if category not in categories:
                categories[category] = 0

            categories[category] += transaction["amount"]

    return categories