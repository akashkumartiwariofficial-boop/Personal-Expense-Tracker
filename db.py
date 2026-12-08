"""SQLite persistence layer shared by transactions and budgets."""
import sqlite3
from pathlib import Path
from datetime import date

DB_PATH = Path(__file__).resolve().parent / "data" / "expense_tracker.db"

def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def init_db():
    with get_connection() as conn:
        conn.executescript("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            transaction_date TEXT NOT NULL,
            transaction_type TEXT NOT NULL CHECK(transaction_type IN ('Income','Expense')),
            amount REAL NOT NULL CHECK(amount > 0),
            category TEXT NOT NULL,
            payment_method TEXT NOT NULL DEFAULT 'Other',
            description TEXT NOT NULL DEFAULT ''
        );
        CREATE TABLE IF NOT EXISTS budgets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            month TEXT NOT NULL,
            category TEXT NOT NULL,
            amount REAL NOT NULL CHECK(amount > 0),
            UNIQUE(month, category)
        );
        """)

def add_transaction(tx_date, tx_type, amount, category, payment_method="Other", description=""):
    if tx_type not in ("Income", "Expense"):
        raise ValueError("Type must be Income or Expense")
    if float(amount) <= 0:
        raise ValueError("Amount must be greater than zero")
    with get_connection() as conn:
        cur = conn.execute("""INSERT INTO transactions
            (transaction_date, transaction_type, amount, category, payment_method, description)
            VALUES (?, ?, ?, ?, ?, ?)""",
            (str(tx_date), tx_type, float(amount), str(category).strip(),
             str(payment_method).strip() or "Other", str(description).strip()))
        return cur.lastrowid

def list_transactions():
    with get_connection() as conn:
        return [dict(r) for r in conn.execute(
            "SELECT * FROM transactions ORDER BY transaction_date DESC, id DESC")]

def update_transaction(tx_id, tx_date, tx_type, amount, category, payment_method, description):
    if tx_type not in ("Income", "Expense") or float(amount) <= 0:
        raise ValueError("Invalid transaction type or amount")
    with get_connection() as conn:
        conn.execute("""UPDATE transactions SET transaction_date=?, transaction_type=?,
            amount=?, category=?, payment_method=?, description=? WHERE id=?""",
            (str(tx_date), tx_type, float(amount), category, payment_method, description, int(tx_id)))

def delete_transaction(tx_id):
    with get_connection() as conn:
        conn.execute("DELETE FROM transactions WHERE id=?", (int(tx_id),))

def save_budget(month, category, amount):
    if float(amount) <= 0:
        raise ValueError("Budget must be greater than zero")
    with get_connection() as conn:
        conn.execute("""INSERT INTO budgets(month, category, amount) VALUES(?,?,?)
            ON CONFLICT(month, category) DO UPDATE SET amount=excluded.amount""",
            (month, category, float(amount)))

def list_budgets(month):
    with get_connection() as conn:
        return [dict(r) for r in conn.execute(
            "SELECT * FROM budgets WHERE month=? ORDER BY category", (month,))]

def delete_budget(budget_id):
    with get_connection() as conn:
        conn.execute("DELETE FROM budgets WHERE id=?", (int(budget_id),))
