
"""Streamlit dashboard for the Personal Expense Tracker."""

from pathlib import Path

import streamlit as st

from Analytics.data_loader import load_from_csv
from Analytics.data_processor import process_transactions

from Analytics.calculations import (
    calculate_summary,
    calculate_category_expenses,
    calculate_monthly_summary
)

from Analytics.visualizations import (
    plot_monthly_summary,
    plot_category_expenses,
    plot_expense_comparison,
    plot_cash_flow
)

from Analytics.insights import generate_insights
from Analytics.comparison import compare_periods


# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Financial Analytics",
    page_icon="💰",
    layout="wide"
)


# --------------------------------------------------
# 2. DATASET LOCATION
# --------------------------------------------------

DATA_FILE = (
    Path(__file__).resolve().parent.parent
    / "sample_data"
    / "financial_tracker_12_months_data.csv"
)


# --------------------------------------------------
# 3. DASHBOARD TITLE
# --------------------------------------------------

st.title("Personal Expense Tracker")

st.subheader("Financial Analytics Dashboard")

st.caption(
    "A summary of your income, expenses and cash flow."
)


# --------------------------------------------------
# 4. LOAD AND PROCESS DATA
# --------------------------------------------------

try:
    data = load_from_csv(DATA_FILE)
    data = process_transactions(data)

except FileNotFoundError:
    st.error(f"Dataset not found: {DATA_FILE}")
    st.stop()

except Exception as error:
    st.error(f"Error loading transaction data: {error}")
    st.stop()


# --------------------------------------------------
# 5. DATE RANGE FILTER
# --------------------------------------------------

st.sidebar.header("Filters")

min_date = data["date"].min().date()
max_date = data["date"].max().date()

selected_dates = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

if isinstance(selected_dates, (tuple, list)):

    if len(selected_dates) == 2:

        start_date, end_date = selected_dates

    elif len(selected_dates) == 1:

        start_date = selected_dates[0]
        end_date = selected_dates[0]

    else:
        start_date = min_date
        end_date = max_date

else:
    start_date = selected_dates
    end_date = selected_dates


filtered_data = data[
    (data["date"].dt.date >= start_date) &
    (data["date"].dt.date <= end_date)

]


# TEMPORARY DEBUGGING

st.sidebar.write("Selected Start:", start_date)
st.sidebar.write("Selected End:", end_date)

st.sidebar.write("Original Rows:", len(data))
st.sidebar.write("Filtered Rows:", len(filtered_data))

# Check whether transactions exist in the selected range.

if filtered_data.empty:
    st.warning("No transactions found in the selected date range.")
    st.stop()


# --------------------------------------------------
# 6. CALCULATE FINANCIAL METRICS
# --------------------------------------------------

summary = calculate_summary(filtered_data)

category_data = calculate_category_expenses(filtered_data)

monthly_data = calculate_monthly_summary(filtered_data)


# --------------------------------------------------
# 7. GENERATE FINANCIAL INSIGHTS
# --------------------------------------------------

financial_insights = generate_insights(
    summary,
    category_data
)


# --------------------------------------------------
# 8. FINANCIAL SUMMARY
# --------------------------------------------------

st.header("Financial Summary")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    label="Total Income",
    value=f"₹{summary['total_income']:,.2f}"
)

col2.metric(
    label="Total Expenses",
    value=f"₹{summary['total_expenses']:,.2f}"
)

col3.metric(
    label="Net Cash Flow",
    value=f"₹{summary['net_cash_flow']:,.2f}"
)

if summary["savings_rate"] is not None:
    rate = f"{summary['savings_rate']:.2f}%"
else:
    rate = "N/A"

col4.metric(
    label="Net Cash-Flow Rate",
    value=rate
)


# --------------------------------------------------
# 9. TRANSACTION OVERVIEW
# --------------------------------------------------

st.divider()

st.header("Transaction Overview")

col1, col2 = st.columns(2)

col1.metric(
    label="Total Transactions",
    value=len(filtered_data)
)

col2.write(
    f"**Selected Date Range:** "
    f"{start_date} to {end_date}"
)


# --------------------------------------------------
# 10. MONTHLY FINANCIAL ANALYSIS
# --------------------------------------------------

st.divider()

st.header("Monthly Financial Analysis")

monthly_chart = plot_monthly_summary(monthly_data)

st.plotly_chart(
    monthly_chart,
    width="stretch"
)


# --------------------------------------------------
# 11. CATEGORY-WISE EXPENSE ANALYSIS
# --------------------------------------------------

st.divider()

st.header("Expense Analysis")

col1, col2 = st.columns(2)

with col1:

    st.subheader("Expense Distribution")

    if not category_data.empty:

        category_pie = plot_category_expenses(category_data)

        st.plotly_chart(
            category_pie,
            width="stretch"
        )

    else:
        st.info("No expense data available for this period.")

with col2:

    st.subheader("Category Comparison")

    if not category_data.empty:

        category_bar = plot_expense_comparison(category_data)

        st.plotly_chart(
            category_bar,
            width="stretch"
        )

    else:
        st.info("No expense data available for this period.")


# --------------------------------------------------
# 12. CASH FLOW ANALYSIS
# --------------------------------------------------

st.divider()

st.header("Cash Flow Analysis")

cash_flow_chart = plot_cash_flow(monthly_data)

st.plotly_chart(
    cash_flow_chart,
    width="stretch"
)


# --------------------------------------------------
# 13. AUTOMATED FINANCIAL INSIGHTS
# --------------------------------------------------

st.divider()

st.header("Financial Insights")

for insight in financial_insights:
    st.info(insight)


# --------------------------------------------------
# 14. TRANSACTION DATA PREVIEW
# --------------------------------------------------

st.divider()

st.header("Transaction Data")

with st.expander("View transactions for selected period"):

    st.dataframe(
        filtered_data,
        width="stretch",
        hide_index=True 
    )



# --------------------------------------------------
# 15. PERIOD COMPARISON
# --------------------------------------------------

st.divider()

st.header("Period Comparison")

st.caption(
    "Compare income, expenses, cash flow and savings rate "
    "between two selected periods."
)

# Get available months from the dataset.
available_months = sorted(
    data["date"].dt.to_period("M").unique()
)

# Set default comparison periods.
if len(available_months) >= 2:

    first_month = available_months[0]
    second_month = available_months[1]

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Period 1")

        period1_dates = st.date_input(
            "Select first period",
            value=(
                first_month.start_time.date(),
                first_month.end_time.date()
            ),
            key="period1_dates"
        )

    with col2:
        st.subheader("Period 2")

        period2_dates = st.date_input(
            "Select second period",
            value=(
                second_month.start_time.date(),
                second_month.end_time.date()
            ),
            key="period2_dates"
        )

    # Validate date selections.
    if (
        len(period1_dates) == 2
        and len(period2_dates) == 2
    ):

        period1_start, period1_end = period1_dates
        period2_start, period2_end = period2_dates

        if (
            period1_start > period1_end
            or period2_start > period2_end
        ):
            st.error("Please select valid date ranges.")

        else:

            result = compare_periods(
                data,
                period1_start,
                period1_end,
                period2_start,
                period2_end
            )

            period1 = result["period1"]
            period2 = result["period2"]
            changes = result["comparison"]

            st.divider()

            st.subheader("Comparison Results")

            # Display financial metrics.
            metrics = [
                ("Income", "income"),
                ("Expenses", "expenses"),
                ("Net Cash Flow", "net_cash_flow"),
                ("Savings Rate", "savings_rate")
            ]

            for label, metric in metrics:

                col1, col2, col3 = st.columns(3)

                value1 = period1[metric]
                value2 = period2[metric]
                change = changes[metric]

                if metric == "savings_rate":

                    display1 = (
                        f"{value1:.2f}%"
                        if value1 is not None else "N/A"
                    )

                    display2 = (
                        f"{value2:.2f}%"
                        if value2 is not None else "N/A"
                    )

                    delta = (
                        f"{change:+.2f} percentage points"
                        if change is not None else "N/A"
                    )

                else:

                    display1 = f"₹{value1:,.2f}"
                    display2 = f"₹{value2:,.2f}"

                    percentage_change = change["percentage_change"]

                    delta = (
                        f"{percentage_change:+.2f}%"
                        if percentage_change is not None
                        else "Percentage change unavailable"
                    )

                col1.metric(
                    label=f"{label} - Period 1",
                    value=display1
                )

                col2.metric(
                    label=f"{label} - Period 2",
                    value=display2
                )

                col3.metric(
                    label=f"{label} - Change",
                    value=delta
                )

                st.divider()

else:
    st.info(
        "At least two different months are required "
        "to use period comparison."
    )
