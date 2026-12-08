
"""Generate automated financial insights."""




def generate_insights(summary, category_expenses):
    """Generate simple insights from financial summary data."""

    insights = []

    total_income = summary["total_income"]
    total_expenses = summary["total_expenses"]
    net_cash_flow = summary["net_cash_flow"]
    savings_rate = summary["savings_rate"]

    # Overall cash flow insight.
    if net_cash_flow > 0:
        insights.append(
            f"Your income exceeds your expenses by {net_cash_flow:.2f}."
        )
    elif net_cash_flow < 0:
        insights.append(
            f"Your expenses exceed your income by {abs(net_cash_flow):.2f}."
        )
    else:
        insights.append("Your income and expenses are equal.")

    # Savings rate insight.
    if savings_rate is not None:
        insights.append(
            f"Your savings rate is {savings_rate:.2f}%."
        )
    else:
        insights.append(
            "Savings rate cannot be calculated because no income is recorded."
        )

    # Highest spending category insight.
    if not category_expenses.empty:
        highest_category = category_expenses.idxmax()
        highest_amount = category_expenses.max()

        if total_expenses > 0:
            category_share = (highest_amount / total_expenses) * 100

            insights.append(
                f"{highest_category} is your highest spending category "
                f"at {highest_amount:.2f} "
                f"({category_share:.2f}% of total expenses)."
            )
    else:
        insights.append("No expenses have been recorded.")

    return insights
