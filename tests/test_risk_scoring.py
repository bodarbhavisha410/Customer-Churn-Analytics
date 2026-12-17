
import pandas as pd

from src.risk_scoring import add_analytical_risk_score


def test_risk_score_columns():

    df = pd.DataFrame({
        "IsActiveMember": [1, 0],
        "Age": [25, 55],
        "NumOfProducts": [2, 1],
        "Balance": [50000, 0],
        "Tenure": [5, 1],
        "Geography": ["France", "Germany"]
    })

    result = add_analytical_risk_score(df)

    assert "AnalyticalRiskScore" in result.columns
    assert "AnalyticalRiskBand" in result.columns


def test_risk_score_range():

    df = pd.DataFrame({
        "IsActiveMember": [0, 1],
        "Age": [60, 25],
        "NumOfProducts": [1, 2],
        "Balance": [0, 50000],
        "Tenure": [1, 5],
        "Geography": ["Germany", "France"]
    })

    result = add_analytical_risk_score(df)

    assert result["AnalyticalRiskScore"].between(0, 100).all()


def test_risk_categories():

    df = pd.DataFrame({
        "IsActiveMember": [1, 0],
        "Age": [25, 60],
        "NumOfProducts": [2, 1],
        "Balance": [50000, 0],
        "Tenure": [5, 1],
        "Geography": ["France", "Germany"]
    })

    result = add_analytical_risk_score(df)

    assert set(result["AnalyticalRiskBand"].astype(str)).issubset(
        {"Low", "Medium", "High"}
    )
