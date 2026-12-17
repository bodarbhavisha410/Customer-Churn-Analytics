
import streamlit as st

def apply_filters(df):

    st.sidebar.header("Customer Filters")

    filtered_df = df.copy()

    filter_columns = [
        "Geography",
        "Gender",
        "AgeGroup",
        "CreditScoreGroup",
        "TenureGroup",
        "BalanceGroup"
    ]

    for column in filter_columns:

        if column not in filtered_df.columns:
            continue

        values = sorted(
            filtered_df[column]
            .dropna()
            .astype(str)
            .unique()
        )

        selected = st.sidebar.multiselect(
            f"Select {column}",
            options=values,
            default=values
        )

        filtered_df = filtered_df[
            filtered_df[column].astype(str).isin(selected)
        ]

    return filtered_df