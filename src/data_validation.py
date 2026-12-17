
import pandas as pd
from config.config import REQUIRED_COLUMNS


def validate_customer_data(df):

    missing_columns = [
        col for col in REQUIRED_COLUMNS
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing columns: {missing_columns}"
        )

    if df.empty:
        raise ValueError("Dataset is empty.")

    if not set(df["Exited"].dropna().unique()).issubset({0, 1}):
        raise ValueError("Exited must contain only 0 and 1.")

    report = {
        "Total Rows": len(df),
        "Total Columns": len(df.columns),
        "Missing Values": int(df.isnull().sum().sum()),
        "Duplicate Rows": int(df.duplicated().sum()),
        "Unique Customers": int(df["CustomerId"].nunique())
    }

    return report
