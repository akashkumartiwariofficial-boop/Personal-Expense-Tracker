
"""Tests for the analytics data loader."""

import unittest
import pandas as pd

from Analytics.data_loader import (
    load_from_csv,
    load_from_dataframe
)



class TestDataLoader(unittest.TestCase):

    def setUp(self):
        self.sample_data = pd.DataFrame({
            "date": ["2026-11-01", "2026-11-02"],
            "amount": [5000, 2000],
            "transaction_type": ["income", "expense"],
            "category": ["Salary", "Food"]
        })

    def test_load_from_dataframe(self):
        result = load_from_dataframe(self.sample_data)

        self.assertEqual(len(result), 2)
        self.assertIn("date", result.columns)
        self.assertIn("amount", result.columns)

    def test_database_column_names(self):
        database_data = pd.DataFrame({
            "transaction_date": ["2026-11-01"],
            "amount": [5000],
            "transaction_type": ["income"],
            "category_name": ["Salary"]
        })

        result = load_from_dataframe(database_data)

        self.assertIn("date", result.columns)
        self.assertIn("category", result.columns)

    def test_missing_required_columns(self):
        incomplete_data = pd.DataFrame({
            "date": ["2026-11-01"],
            "amount": [5000]
        })

        with self.assertRaises(ValueError):
            load_from_dataframe(incomplete_data)

    def test_invalid_input_type(self):
        with self.assertRaises(TypeError):
            load_from_dataframe([5000, 2000])

    def test_load_from_csv(self):
        file_path = (
            "sample_data/"
            "financial_tracker_12_months_data.csv"
        )

        result = load_from_csv(file_path)

        self.assertEqual(len(result), 180)
        self.assertIn("date", result.columns)
        self.assertIn("category", result.columns)


if __name__ == "__main__":
    unittest.main()
