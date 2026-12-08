
"""Tests for financial calculations."""

import unittest
import pandas as pd

from Analytics.calculations import (
    calculate_summary,
    calculate_category_expenses,
    calculate_monthly_summary
)


class TestCalculations(unittest.TestCase):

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

    def test_calculate_summary(self):
        result = calculate_summary(self.data)

        self.assertEqual(result["total_income"], 40000)
        self.assertEqual(result["total_expenses"], 7000)
        self.assertEqual(result["net_cash_flow"], 33000)
        self.assertAlmostEqual(result["savings_rate"], 82.5)

    def test_category_expenses(self):
        result = calculate_category_expenses(self.data)

        self.assertEqual(result["Food"], 5000)
        self.assertEqual(result["Travel"], 2000)

    def test_monthly_summary(self):
        result = calculate_monthly_summary(self.data)

        self.assertEqual(result.loc["2026-11", "income"], 30000)
        self.assertEqual(result.loc["2026-11", "expenses"], 7000)
        self.assertEqual(result.loc["2026-11", "net_cash_flow"], 23000)

        self.assertEqual(result.loc["2026-12", "income"], 10000)
        self.assertEqual(result.loc["2026-12", "expenses"], 0)
        self.assertEqual(result.loc["2026-12", "net_cash_flow"], 10000)

    def test_zero_income_savings_rate(self):
        data = self.data[
            self.data["transaction_type"] == "expense"
        ]

        result = calculate_summary(data)

        self.assertIsNone(result["savings_rate"])


if __name__ == "__main__":
    unittest.main()
