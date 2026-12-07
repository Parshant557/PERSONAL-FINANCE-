# utils/graph_utils.py

import pandas as pd
import plotly.express as px
from database.database import get_transactions


# -----------------------------------
# Convert Database to DataFrame
# -----------------------------------
def get_dataframe(user_id):

    transactions = get_transactions(user_id)

    if not transactions:
        return pd.DataFrame(
            columns=[
                "date",
                "type",
                "category",
                "amount"
            ]
        )

    data = []

    for t in transactions:
        data.append({
            "date": t["date"],
            "type": t["type"],
            "category": t["category"],
            "amount": t["amount"]
        })

    df = pd.DataFrame(data)

    df["date"] = pd.to_datetime(df["date"])

    return df


# -----------------------------------
# Income vs Expense Line Chart
# -----------------------------------
def income_expense_chart(user_id):

    df = get_dataframe(user_id)

    if df.empty:
        return None

    summary = (
        df.groupby(["date", "type"])["amount"]
        .sum()
        .reset_index()
    )

    fig = px.line(
        summary,
        x="date",
        y="amount",
        color="type",
        markers=True,
        title="Income vs Expense"
    )

    return fig


# -----------------------------------
# Expense Pie Chart
# -----------------------------------
def expense_pie_chart(user_id):

    df = get_dataframe(user_id)

    if df.empty:
        return None

    expense = df[df["type"] == "Expense"]

    if expense.empty:
        return None

    summary = (
        expense.groupby("category")["amount"]
        .sum()
        .reset_index()
    )

    fig = px.pie(
        summary,
        values="amount",
        names="category",
        title="Expense by Category"
    )

    return fig


# -----------------------------------
# Monthly Bar Chart
# -----------------------------------
def monthly_chart(user_id):

    df = get_dataframe(user_id)

    if df.empty:
        return None

    df["month"] = df["date"].dt.strftime("%Y-%m")

    summary = (
        df.groupby(["month", "type"])["amount"]
        .sum()
        .reset_index()
    )

    fig = px.bar(
        summary,
        x="month",
        y="amount",
        color="type",
        barmode="group",
        title="Monthly Income & Expense"
    )

    return fig


# -----------------------------------
# Last 30 Days Chart
# -----------------------------------
def last_30_days_chart(user_id):

    df = get_dataframe(user_id)

    if df.empty:
        return None

    df = df[df["date"] >= (pd.Timestamp.today() - pd.Timedelta(days=30))]

    if df.empty:
        return None

    fig = px.line(
        df,
        x="date",
        y="amount",
        color="type",
        markers=True,
        title="Last 30 Days"
    )

    return fig


# -----------------------------------
# Last 2 Months Chart
# -----------------------------------
def last_2_months_chart(user_id):

    df = get_dataframe(user_id)

    if df.empty:
        return None

    df = df[df["date"] >= (pd.Timestamp.today() - pd.Timedelta(days=60))]

    if df.empty:
        return None

    fig = px.line(
        df,
        x="date",
        y="amount",
        color="type",
        markers=True,
        title="Last 2 Months"
    )

    return fig


# -----------------------------------
# Last 1 Year Chart
# -----------------------------------
def yearly_chart(user_id):

    df = get_dataframe(user_id)

    if df.empty:
        return None

    df = df[df["date"] >= (pd.Timestamp.today() - pd.Timedelta(days=365))]

    if df.empty:
        return None

    df["month"] = df["date"].dt.strftime("%b %Y")

    summary = (
        df.groupby(["month", "type"])["amount"]
        .sum()
        .reset_index()
    )

    fig = px.bar(
        summary,
        x="month",
        y="amount",
        color="type",
        barmode="group",
        title="Last 1 Year"
    )

    return fig