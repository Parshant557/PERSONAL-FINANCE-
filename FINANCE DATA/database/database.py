# database/database.py

import sqlite3
from datetime import datetime


DB_NAME = "database/finance.db"


# ----------------------------
# Database Connection
# ----------------------------
def get_connection():
    conn = sqlite3.connect(DB_NAME, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


# ----------------------------
# Create Tables
# ----------------------------
def create_tables():
    conn = get_connection()
    cur = conn.cursor()

    # Users Table
    cur.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER,
        gender TEXT,
        gmail TEXT,
        password TEXT NOT NULL
    )
    """)

    # Transactions Table
    cur.execute("""
    CREATE TABLE IF NOT EXISTS transactions(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        type TEXT,
        category TEXT,
        amount REAL,
        notes TEXT,
        date TEXT,
        FOREIGN KEY(user_id) REFERENCES users(id)
    )
    """)

    conn.commit()
    conn.close()


# ----------------------------
# User Functions
# ----------------------------
def register_user(name, age, gender, gmail, password):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO users(name,age,gender,gmail,password)
        VALUES(?,?,?,?,?)
    """, (name, age, gender, gmail, password))

    conn.commit()
    conn.close()

def login_user(name):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT *
        FROM users
        WHERE name=?
    """, (name,))

    user = cur.fetchone()

    conn.close()

    return user

def get_user(user_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM users WHERE id=?", (user_id,))
    user = cur.fetchone()

    conn.close()
    return user


# ----------------------------
# Transaction Functions
# ----------------------------
def add_transaction(user_id, trans_type, category, amount, notes):
    conn = get_connection()
    cur = conn.cursor()

    today = datetime.now().strftime("%Y-%m-%d")

    cur.execute("""
        INSERT INTO transactions
        (user_id,type,category,amount,notes,date)
        VALUES(?,?,?,?,?,?)
    """, (user_id, trans_type, category, amount, notes, today))

    conn.commit()
    conn.close()


def get_transactions(user_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT *
        FROM transactions
        WHERE user_id=?
        ORDER BY date DESC,id DESC
    """, (user_id,))

    data = cur.fetchall()

    conn.close()
    return data


def delete_transaction(transaction_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        DELETE FROM transactions
        WHERE id=?
    """, (transaction_id,))

    conn.commit()
    conn.close()


def clear_history(user_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        DELETE FROM transactions
        WHERE user_id=?
    """, (user_id,))

    conn.commit()
    conn.close()


# ----------------------------
# Dashboard Totals
# ----------------------------
def get_total_income(user_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT SUM(amount)
        FROM transactions
        WHERE user_id=?
        AND type='Income'
    """, (user_id,))

    total = cur.fetchone()[0]

    conn.close()
    return total if total else 0


def get_total_expense(user_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT SUM(amount)
        FROM transactions
        WHERE user_id=?
        AND type='Expense'
    """, (user_id,))

    total = cur.fetchone()[0]

    conn.close()
    return total if total else 0


def get_balance(user_id):
    income = get_total_income(user_id)
    expense = get_total_expense(user_id)

    return income - expense


# ----------------------------
# Graph Data
# ----------------------------
def get_graph_data(user_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT date,type,SUM(amount) as total
        FROM transactions
        WHERE user_id=?
        GROUP BY date,type
        ORDER BY date
    """, (user_id,))

    data = cur.fetchall()

    conn.close()
    return data


# Create tables automatically
create_tables()


