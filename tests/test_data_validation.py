
import pandas as pd
import pytest

from src.data_validation import validate_customer_data

def sample_data():

    return pd.DataFrame({

        "CustomerId": [1],

        "CreditScore": [700],

        "Geography": ["France"],

        "Gender": ["Female"],

        "Age": [35],

        "Tenure": [5],

        "Balance": [1000],

        "NumOfProducts": [2],

        "HasCrCard": [1],

        "IsActiveMember": [1],

        "EstimatedSalary": [50000],

        "Exited": [0]

    })

def test_valid_dataset():

    result = validate_customer_data(
        sample_data()
    )

    assert result["Total Rows"] == 1

def test_missing_column():

    df = sample_data().drop(
        columns=["Exited"]
    )

    with pytest.raises(ValueError):

        validate_customer_data(df)