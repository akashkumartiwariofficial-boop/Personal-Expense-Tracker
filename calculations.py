
"""Calculate financial metrics from processed transaction data."""

import pandas as pd
from . import config

def calculate_summary(data):
    """Calculate total income, expenses, net cash flow and savings rate."""

    total_income = data.loc[
        data["transaction_type"] == config.INCOME, "amount"
    ].sum()

    total_expenses = data.loc[
        data["transaction_type"] == config.EXPENSE, "amount"
    ].sum()

    net_cash_flow = total_income - total_expenses

    if total_income > 0:
        savings_rate = (net_cash_flow / total_income) * 100
    else:
        savings_rate = None

    return {
        "total_income": total_income,
        "total_expenses": total_expenses,
        "net_cash_flow": net_cash_flow,
        "savings_rate": savings_rate,
    }


def calculate_category_expenses(data):
    """Calculate total expenses for each category."""

    expenses = data[
        data["transaction_type"] == config.EXPENSE
    ]

    category_totals = (
        expenses.groupby("category")["amount"]
        .sum()
        .sort_values(ascending=False)
    )

    return category_totals


def calculate_monthly_summary(data):
    """Calculate monthly income, expenses and net cash flow."""

    data = data.copy()

    # Extract year and month from the transaction date.
    data["month"] = data["date"].dt.to_period("M").astype(str)

    # Group transactions by month and transaction type.
    monthly_data = (
        data.groupby(["month", "transaction_type"])["amount"]
        .sum()
        .unstack(fill_value=0)
    )

    # Ensure both columns exist, even if a month has only one type.
    for transaction_type in config.VALID_TRANSACTION_TYPES:
        if transaction_type not in monthly_data.columns:
            monthly_data[transaction_type] = 0

    monthly_data = monthly_data.rename(
        columns={
            config.INCOME: "income",
            config.EXPENSE: "expenses",
        }
    )

    # Calculate monthly net cash flow.
    monthly_data["net_cash_flow"] = (
        monthly_data["income"] - monthly_data["expenses"]
    )

    return monthly_data[
        ["income", "expenses", "net_cash_flow"]
    ].sort_index()
