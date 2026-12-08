"""Tests for financial period comparison functions."""

import unittest
import pandas as pd

from Analytics.comparison import (
    get_period_summary,
    calculate_change,
    compare_periods,
    compare_months
)


class TestComparison(unittest.TestCase):

    def setUp(self):
        """Create sample transaction data for testing."""

        self.data = pd.DataFrame({
            "date": pd.to_datetime([
                "2026-01-05",
                "2026-01-10",
                "2026-02-05",
                "2026-02-10",
            ]),
            "amount": [1000, 400, 1500, 500],
            "transaction_type": [
                "income",
                "expense",
                "income",
                "expense",
            ]
        })

    def test_period_summary(self):
        """Check financial summary for one period."""

        result = get_period_summary(
            self.data, "2026-01-01", "2026-01-31"
        )

        self.assertEqual(result["income"], 1000)
        self.assertEqual(result["expenses"], 400)
        self.assertEqual(result["net_cash_flow"], 600)
        self.assertAlmostEqual(result["savings_rate"], 60)

    def test_calculate_change(self):
        """Check absolute and percentage change."""

        result = calculate_change(100, 150)

        self.assertEqual(result["absolute_change"], 50)
        self.assertEqual(result["percentage_change"], 50)

    def test_zero_old_value(self):
        """Check percentage change when the old value is zero."""

        result = calculate_change(0, 100)

        self.assertEqual(result["absolute_change"], 100)
        self.assertIsNone(result["percentage_change"])

    def test_compare_periods(self):
        """Check comparison between January and February."""

        result = compare_periods(
            self.data,
            "2026-01-01",
            "2026-01-31",
            "2026-02-01",
            "2026-02-28"
        )

        self.assertEqual(result["period1"]["net_cash_flow"], 600)
        self.assertEqual(result["period2"]["net_cash_flow"], 1000)

        self.assertEqual(
            result["comparison"]["net_cash_flow"]["absolute_change"],
            400
        )

    def test_compare_months(self):
        """Check month comparison using YYYY-MM format."""

        result = compare_months(
            self.data, "2026-01", "2026-02"
        )

        self.assertEqual(result["period1"]["income"], 1000)
        self.assertEqual(result["period2"]["income"], 1500)

    def test_invalid_date_range(self):
        """Check that reversed date ranges raise an error."""

        with self.assertRaises(ValueError):
            get_period_summary(
                self.data, "2026-02-01", "2026-01-01"
            )


if __name__ == "__main__":
    unittest.main()