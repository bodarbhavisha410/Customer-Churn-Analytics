
import pandas as pd

from config.config import (
    RAW_DATA_PATH,
    PROCESSED_DATA_PATH
)

from src.data_validation import validate_customer_data


def load_data(path=RAW_DATA_PATH):

    if not path.exists():
        raise FileNotFoundError(
            f"CSV file not found: {path}"
        )

    df = pd.read_csv(path)

    validate_customer_data(df)

    return df


def clean_data(df):

    df = df.copy()

    # Remove duplicate rows
    df = df.drop_duplicates()

    # Handle missing numerical values
    numeric_columns = df.select_dtypes(
        include="number"
    ).columns

    for col in numeric_columns:

        if df[col].isnull().any():

            df[col] = df[col].fillna(
                df[col].median()
            )

    # Handle missing categorical values
    categorical_columns = df.select_dtypes(
        include="object"
    ).columns

    for col in categorical_columns:

        if df[col].isnull().any():

            mode_value = df[col].mode()

            replacement = (
                mode_value.iloc[0]
                if not mode_value.empty
                else "Unknown"
            )

            df[col] = df[col].fillna(replacement)

    return df


def save_clean_data(df):

    PROCESSED_DATA_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    df.to_csv(
        PROCESSED_DATA_PATH,
        index=False
    )

    print("Cleaned dataset saved successfully!")
