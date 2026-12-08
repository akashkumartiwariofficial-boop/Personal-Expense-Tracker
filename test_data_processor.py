
"""Tests for the analytics data processor."""

import unittest
import pandas as pd

from Analytics.data_processor import process_transactions


class TestDataProcessor(unittest.TestCase):

    def setUp(self):
        self.sample_data = pd.DataFrame({
            "date": ["2026-11-01", "2026-11-02"],
            "amount": [5000, 2000],
            "transaction_type": ["INCOME", "expense"],
            "category": [" Salary ", "Food"]
        })

    def test_process_valid_data(self):
        result = process_transactions(self.sample_data)

        self.assertEqual(len(result), 2)
        self.assertTrue(
            pd.api.types.is_datetime64_any_dtype(result["date"])
        )
        self.assertEqual(result["transaction_type"].tolist(),
                         ["income", "expense"])
        self.assertEqual(result["category"].tolist(),
                         ["Salary", "Food"])

    def test_invalid_date(self):
        data = self.sample_data.copy()
        data.loc[0, "date"] = "invalid-date"

        with self.assertRaises(ValueError):
            process_transactions(data)

    def test_invalid_amount(self):
        data = self.sample_data.copy()
        data.loc[0, "amount"] = -500

        with self.assertRaises(ValueError):
            process_transactions(data)

    def test_invalid_transaction_type(self):
        data = self.sample_data.copy()
        data.loc[0, "transaction_type"] = "transfer"

        with self.assertRaises(ValueError):
            process_transactions(data)

    def test_missing_category(self):
        data = self.sample_data.copy()
        data.loc[0, "category"] = ""

        with self.assertRaises(ValueError):
            process_transactions(data)


if __name__ == "__main__":
    unittest.main()
