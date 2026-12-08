
"""Load transaction data from CSV files or Pandas DataFrames."""

from pathlib import Path

import pandas as pd

from . import config


def load_from_csv(file_path):
    """Read transaction data from a CSV file."""
    data = pd.read_csv(file_path)
    return load_from_dataframe(data)


def load_from_dataframe(data):
    """Accept a DataFrame and standardize its column names."""

    if not isinstance(data, pd.DataFrame):
        raise TypeError("Input must be a Pandas DataFrame.")

    data = data.copy()

    # Remove extra spaces and standardize column names.
    data.columns = [
        str(column).strip().lower()
        for column in data.columns
    ]

    # Convert database column names to standard names.
    data = data.rename(columns=config.COLUMN_ALIASES)

    # Check whether required columns are present.
    missing_columns = [
        column
        for column in config.REQUIRED_COLUMNS
        if column not in data.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    return data
