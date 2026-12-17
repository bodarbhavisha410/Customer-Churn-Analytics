
import pandas as pd


def add_analytical_risk_score(df):

    df = df.copy()

    score = (
        (df["IsActiveMember"] == 0).astype(int) * 30
        +
        (df["Age"] >= 50).astype(int) * 15
        +
        (df["NumOfProducts"] == 1).astype(int) * 20
        +
        (df["Balance"] == 0).astype(int) * 15
        +
        (df["Tenure"] <= 2).astype(int) * 10
        +
        (df["Geography"] == "Germany").astype(int) * 10
    )

    df["AnalyticalRiskScore"] = score.clip(0, 100)

    df["AnalyticalRiskBand"] = pd.cut(
        df["AnalyticalRiskScore"],
        bins=[-1, 30, 60, 100],
        labels=["Low", "Medium", "High"]
    )

    return df
