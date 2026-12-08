
"""Configuration for the analytics module."""

# Standard column names
TRANSACTION_ID_COLUMN = "transaction_id"
DATE_COLUMN = "date"
AMOUNT_COLUMN = "amount"
TRANSACTION_TYPE_COLUMN = "transaction_type"
CATEGORY_COLUMN = "category"
DESCRIPTION_COLUMN = "description"

# Columns required for analytics
REQUIRED_COLUMNS = (
    DATE_COLUMN,
    AMOUNT_COLUMN,
    TRANSACTION_TYPE_COLUMN,
    CATEGORY_COLUMN,
)

# Optional columns
OPTIONAL_COLUMNS = (
    TRANSACTION_ID_COLUMN,
    DESCRIPTION_COLUMN,
)

# Transaction types
INCOME = "income"
EXPENSE = "expense"

VALID_TRANSACTION_TYPES = {
    INCOME,
    EXPENSE,
}

# Convert database column names into standard names
COLUMN_ALIASES = {
    "transaction_date": DATE_COLUMN,
    "category_name": CATEGORY_COLUMN,
    "transaction_id": TRANSACTION_ID_COLUMN,
    "date": DATE_COLUMN,
    "amount": AMOUNT_COLUMN,
    "transaction_type": TRANSACTION_TYPE_COLUMN,
    "category": CATEGORY_COLUMN,
    "description": DESCRIPTION_COLUMN,
}
