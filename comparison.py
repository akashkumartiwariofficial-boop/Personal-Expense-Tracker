
"""Compare financial performance across two periods."""

import pandas as pd
from . import config


def get_period_summary(data, start_date, end_date):
    """Calculate financial metrics for a specified date range."""

    start_date = pd.to_datetime(start_date).normalize()
    end_date = pd.to_datetime(end_date).normalize()

    if start_date > end_date:
        raise ValueError("Start date cannot be after end date.")

    # Add one day to make the selected end date inclusive.
    end_date_exclusive = end_date + pd.Timedelta(days=1)

    period_data = data[
        (data["date"] >= start_date) &
        (data["date"] < end_date_exclusive)
    ]

    total_income = period_data.loc[
        period_data["transaction_type"] == config.INCOME,
        "amount"
    ].sum()

    total_expenses = period_data.loc[
        period_data["transaction_type"] == config.EXPENSE,
        "amount"
    ].sum()

    net_cash_flow = total_income - total_expenses

    if total_income > 0:
        savings_rate = (net_cash_flow / total_income) * 100
    else:
        savings_rate = None

    return {
        "income": total_income,
        "expenses": total_expenses,
        "net_cash_flow": net_cash_flow,
        "savings_rate": savings_rate,
    }


def calculate_change(old_value, new_value):
    """Calculate absolute and percentage change."""

    absolute_change = new_value - old_value

    if old_value > 0:
        percentage_change = (absolute_change / old_value) * 100
    else:
        percentage_change = None

    return {
        "absolute_change": absolute_change,
        "percentage_change": percentage_change,
    }


def compare_periods(
    data,
    period1_start,
    period1_end,
    period2_start,
    period2_end
):
    """Compare financial performance across two date ranges."""

    period1 = get_period_summary(
        data, period1_start, period1_end
    )

    period2 = get_period_summary(
        data, period2_start, period2_end
    )

    comparison = {}

    for metric in ["income", "expenses", "net_cash_flow"]:
        comparison[metric] = calculate_change(
            period1[metric],
            period2[metric]
        )

    if (
        period1["savings_rate"] is not None
        and period2["savings_rate"] is not None
    ):
        # Savings-rate change is expressed in percentage points.
        comparison["savings_rate"] = (
            period2["savings_rate"] - period1["savings_rate"]
        )
    else:
        comparison["savings_rate"] = None

    return {
        "period1": period1,
        "period2": period2,
        "comparison": comparison,
    }


def compare_months(data, month1, month2):
    """Compare two months using YYYY-MM format."""

    month1_start = pd.Period(month1, freq="M").start_time
    month1_end = pd.Period(month1, freq="M").end_time

    month2_start = pd.Period(month2, freq="M").start_time
    month2_end = pd.Period(month2, freq="M").end_time

    return compare_periods(
        data,
        month1_start,
        month1_end,
        month2_start,
        month2_end
    )
