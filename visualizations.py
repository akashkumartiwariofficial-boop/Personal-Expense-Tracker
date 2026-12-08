
"""Create financial charts using Plotly."""

import plotly.express as px


def plot_monthly_summary(monthly_data):
    """Create a grouped bar chart of monthly income and expenses."""

    if monthly_data.empty:
        raise ValueError("No monthly data available to visualize.")

    chart_data = monthly_data.reset_index()

    fig = px.bar(
        chart_data,
        x="month",
        y=["income", "expenses"],
        barmode="group",
        title="Monthly Income vs Expenses",
        labels={
            "month": "Month",
            "value": "Amount",
            "variable": "Transaction Type",
        },
        text_auto=True,
    )

    fig.update_layout(
        xaxis_title="Month",
        yaxis_title="Amount",
        legend_title="Transaction Type",
    )

    return fig


def plot_category_expenses(category_data):
    """Create a pie chart showing category-wise expenses."""

    if category_data.empty:
        raise ValueError("No category expense data available.")

    fig = px.pie(
        names=category_data.index,
        values=category_data.values,
        title="Expense Distribution by Category",
        hole=0.3,
    )

    return fig


def plot_expense_comparison(category_data):
    """Create a horizontal bar chart ranking expense categories."""

    if category_data.empty:
        raise ValueError("No category expense data available.")

    chart_data = (
        category_data
        .sort_values(ascending=True)
        .reset_index()
    )

    chart_data.columns = ["category", "amount"]

    fig = px.bar(
        chart_data,
        x="amount",
        y="category",
        orientation="h",
        title="Category-wise Expense Comparison",
        labels={
            "amount": "Expense Amount",
            "category": "Category",
        },
        text_auto=True,
    )

    fig.update_layout(
        xaxis_title="Expense Amount",
        yaxis_title="Category",
    )

    return fig


def plot_cash_flow(monthly_data):
    """Create a line chart showing monthly net cash flow."""

    if monthly_data.empty:
        raise ValueError("No monthly data available to visualize.")

    chart_data = monthly_data.reset_index()

    fig = px.line(
        chart_data,
        x="month",
        y="net_cash_flow",
        markers=True,
        title="Monthly Net Cash Flow",
        labels={
            "month": "Month",
            "net_cash_flow": "Net Cash Flow",
        },
    )

    fig.update_layout(
        xaxis_title="Month",
        yaxis_title="Net Cash Flow",
    )

    return fig
