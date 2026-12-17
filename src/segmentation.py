
import pandas as pd


def add_segments(df):

    df = df.copy()

    # Age Segmentation
    df["AgeGroup"] = pd.cut(
        df["Age"],
        bins=[0, 29, 45, 60, float("inf")],
        labels=[
            "Below 30",
            "30-45",
            "46-60",
            "60+"
        ]
    )

    # Credit Score Segmentation
    df["CreditScoreGroup"] = pd.cut(
        df["CreditScore"],
        bins=[
            -float("inf"),
            579,
            669,
            float("inf")
        ],
        labels=[
            "Low",
            "Medium",
            "High"
        ]
    )

    # Tenure Segmentation
    df["TenureGroup"] = pd.cut(
        df["Tenure"],
        bins=[
            -1,
            2,
            5,
            float("inf")
        ],
        labels=[
            "New",
            "Mid-term",
            "Long-term"
        ]
    )

    # Balance Segmentation
    df["BalanceGroup"] = pd.cut(
        df["Balance"],
        bins=[
            -0.01,
            0,
            50000,
            float("inf")
        ],
        labels=[
            "Zero",
            "Low",
            "High"
        ]
    )

    return df
