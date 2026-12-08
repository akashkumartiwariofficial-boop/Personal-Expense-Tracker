
"""Tests for Plotly visualizations."""

import unittest
import pandas as pd
import plotly.graph_objects as go

from Analytics.calculations import (
    calculate_category_expenses,
    calculate_monthly_summary
)

from Analytics.visualizations import (
    plot_monthly_summary,
    plot_category_expenses,
    plot_expense_comparison,
    plot_cash_flow
)


class TestVisualizations(unittest.TestCase):

    def setUp(self):
        self.data = pd.DataFrame({
            "date": pd.to_datetime([
                "2026-11-01",
                "2026-11-02",
                "2026-11-03",
                "2026-12-01"
            ]),
            "amount": [30000, 5000, 2000, 10000],
            "transaction_type": [
                "income",
                "expense",
                "expense",
                "income"
            ],
            "category": [
                "Salary",
                "Food",
                "Travel",
                "Salary"
            ]
        })

        self.monthly_data = calculate_monthly_summary(self.data)
        self.category_data = calculate_category_expenses(self.data)

    def test_monthly_summary_chart(self):
        result = plot_monthly_summary(self.monthly_data)
        self.assertIsInstance(result, go.Figure)

    def test_category_pie_chart(self):
        result = plot_category_expenses(self.category_data)
        self.assertIsInstance(result, go.Figure)

    def test_expense_comparison_chart(self):
        result = plot_expense_comparison(self.category_data)
        self.assertIsInstance(result, go.Figure)

    def test_cash_flow_chart(self):
        result = plot_cash_flow(self.monthly_data)
        self.assertIsInstance(result, go.Figure)

    def test_empty_monthly_data(self):
        with self.assertRaises(ValueError):
            plot_monthly_summary(pd.DataFrame())

    def test_empty_category_data(self):
        with self.assertRaises(ValueError):
            plot_category_expenses(pd.Series(dtype=float))


if __name__ == "__main__":
    unittest.main()
