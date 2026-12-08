
"""Clean and prepare transaction data for analysis."""

import pandas as pd
from . import config


def process_transactions(data):
    """Clean and validate transaction data."""

    if not isinstance(data, pd.DataFrame):
        raise TypeError("Input must be a Pandas DataFrame.")

    # Work on a copy so the original data remains unchanged.
    data = data.copy()

    # Check required columns.
    missing_columns = [
        column
        for column in config.REQUIRED_COLUMNS
        if column not in data.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    # Convert dates into proper Pandas datetime format.
    data["date"] = pd.to_datetime(
        data["date"],
        errors="coerce"
    )

    invalid_dates = data["date"].isna()

    if invalid_dates.any():
        raise ValueError(
            f"Invalid dates found at rows: "
            f"{data.index[invalid_dates].tolist()}"
        )

    # Convert transaction amounts into numeric values.
    data["amount"] = pd.to_numeric(
        data["amount"],
        errors="coerce"
    )

    invalid_amounts = (
        data["amount"].isna() | (data["amount"] <= 0)
    )

    if invalid_amounts.any():
        raise ValueError(
            f"Invalid amounts found at rows: "
            f"{data.index[invalid_amounts].tolist()}"
        )

    # Standardize transaction types.
    data["transaction_type"] = (
        data["transaction_type"]
        .astype("string")
        .str.strip()
        .str.lower()
    )

    invalid_types = ~data["transaction_type"].isin(
        config.VALID_TRANSACTION_TYPES
    )

    if invalid_types.any():
        raise ValueError(
            f"Invalid transaction types found: "
            f"{data.loc[invalid_types, 'transaction_type'].tolist()}"
        )

    # Clean category names.
    data["category"] = (
        data["category"]
        .astype("string")
        .str.strip()
    )

    invalid_categories = (
        data["category"].isna() | (data["category"] == "")
    )

    if invalid_categories.any():
        raise ValueError("Some transactions have missing categories.")

    return data
