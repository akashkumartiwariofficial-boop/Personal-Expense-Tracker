import sqlite3

DB_NAME = "expense_tracker.db"


# 1. Create budget table
def create_budget_table():
    connection = sqlite3.connect(DB_NAME)

    try:
        cursor = connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS budgets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                month TEXT NOT NULL,
                category TEXT NOT NULL,
                amount REAL NOT NULL CHECK(amount > 0),
                UNIQUE(month, category)
            )
        """)

        connection.commit()

    finally:
        connection.close()


# 2. Save a new budget or update an existing one
def save_budget(month, category, amount):
    if amount <= 0:
        raise ValueError("Budget must be greater than zero.")

    connection = sqlite3.connect(DB_NAME)

    try:
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO budgets (month, category, amount)
            VALUES (?, ?, ?)
            ON CONFLICT(month, category)
            DO UPDATE SET amount = excluded.amount
        """, (month, category, amount))

        connection.commit()

    finally:
        connection.close()


# 3. Get budgets for a selected month
def get_budgets(month):
    connection = sqlite3.connect(DB_NAME)

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT category, amount
            FROM budgets
            WHERE month = ?
            ORDER BY category
        """, (month,))

        return cursor.fetchall()

    finally:
        connection.close()


# 4. Update an existing budget
def update_budget(month, category, amount):
    if amount <= 0:
        raise ValueError("Budget must be greater than zero.")

    connection = sqlite3.connect(DB_NAME)

    try:
        cursor = connection.cursor()

        cursor.execute("""
            UPDATE budgets
            SET amount = ?
            WHERE month = ? AND category = ?
        """, (amount, month, category))

        connection.commit()

    finally:
        connection.close()


# 5. Delete a budget
def delete_budget(month, category):
    connection = sqlite3.connect(DB_NAME)

    try:
        cursor = connection.cursor()

        cursor.execute("""
            DELETE FROM budgets
            WHERE month = ? AND category = ?
        """, (month, category))

        connection.commit()

    finally:
        connection.close()