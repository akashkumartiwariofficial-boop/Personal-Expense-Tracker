
"""Tests for automated financial insights."""

import unittest
import pandas as pd

from Analytics.insights import generate_insights


class TestInsights(unittest.TestCase):

    def test_positive_cash_flow(self):
        summary = {
            "total_income": 50000,
            "total_expenses": 30000,
            "net_cash_flow": 20000,
            "savings_rate": 40.0
        }

        categories = pd.Series(
            [20000, 10000],
            index=["Housing", "Groceries"]
        )

        insights = generate_insights(summary, categories)

        self.assertTrue(
            any("income exceeds" in item for item in insights)
        )

    def test_negative_cash_flow(self):
        summary = {
            "total_income": 30000,
            "total_expenses": 40000,
            "net_cash_flow": -10000,
            "savings_rate": -33.33
        }

        categories = pd.Series(
            [25000, 15000],
            index=["Housing", "Dining"]
        )

        insights = generate_insights(summary, categories)

        self.assertTrue(
            any("expenses exceed" in item for item in insights)
        )

    def test_zero_cash_flow(self):
        summary = {
            "total_income": 30000,
            "total_expenses": 30000,
            "net_cash_flow": 0,
            "savings_rate": 0.0
        }

        categories = pd.Series(
            [20000, 10000],
            index=["Housing", "Groceries"]
        )

        insights = generate_insights(summary, categories)

        self.assertTrue(
            any("income and expenses are equal" in item for item in insights)
        )

    def test_zero_income(self):
        summary = {
            "total_income": 0,
            "total_expenses": 10000,
            "net_cash_flow": -10000,
            "savings_rate": None
        }

        categories = pd.Series(
            [10000],
            index=["Housing"]
        )

        insights = generate_insights(summary, categories)

        self.assertTrue(
            any("Savings rate cannot be calculated" in item for item in insights)
        )

    def test_highest_spending_category(self):
        summary = {
            "total_income": 50000,
            "total_expenses": 30000,
            "net_cash_flow": 20000,
            "savings_rate": 40.0
        }

        categories = pd.Series(
            [20000, 10000],
            index=["Housing", "Groceries"]
        )

        insights = generate_insights(summary, categories)

        self.assertTrue(
            any("Housing is your highest spending category" in item for item in insights)
        )

    def test_no_expenses(self):
        summary = {
            "total_income": 50000,
            "total_expenses": 0,
            "net_cash_flow": 50000,
            "savings_rate": 100.0
        }

        categories = pd.Series(dtype=float)

        insights = generate_insights(summary, categories)

        self.assertTrue(
            any("No expenses have been recorded" in item for item in insights)
        )


if __name__ == "__main__":
    unittest.main()
