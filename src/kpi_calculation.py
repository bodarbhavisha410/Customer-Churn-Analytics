
import pandas as pd


def calculate_kpis(df):

    total_customers = len(df)

    churned_customers = int(
        df["Exited"].sum()
    )

    retained_customers = (
        total_customers - churned_customers
    )

    churn_rate = (
        churned_customers / total_customers * 100
        if total_customers > 0 else 0
    )

    retention_rate = (
        retained_customers / total_customers * 100
        if total_customers > 0 else 0
    )

    high_balance = df[
        df["Balance"] >= df["Balance"].quantile(0.75)
    ]

    high_value_churn = (
        high_balance["Exited"].mean() * 100
        if len(high_balance) > 0 else 0
    )

    active_customers = df[
        df["IsActiveMember"] == 1
    ]

    active_churn_rate = (
        active_customers["Exited"].mean() * 100
        if len(active_customers) > 0 else 0
    )

    return {
        "customers": total_customers,
        "churned": churned_customers,
        "retained": retained_customers,
        "churn_rate": churn_rate,
        "retention_rate": retention_rate,
        "high_value_churn": high_value_churn,
        "active_churn_rate": active_churn_rate
    }


def churn_by_group(df, column):

    result = (
        df.groupby(column, observed=False)["Exited"]
        .agg(
            customers="count",
            churned="sum",
            churn_rate="mean"
        )
        .reset_index()
    )

    result["churn_rate"] *= 100

    return result
