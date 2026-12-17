import streamlit as st
import plotly.express as px

from src.visualizations import churn_bar, age_distribution


def show_charts(df):

    if df.empty:
        st.warning("No customer data available for selected filters.")
        return

    st.subheader("Geographical Churn Analysis")

    fig = churn_bar(
        df,
        "Geography",
        "Country-wise Customer Churn Rate"
    )
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Age Distribution")

    fig = age_distribution(df)
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Customer Segment Analysis")

    columns = [
        ("AgeGroup", "Age Group-wise Churn"),
        ("TenureGroup", "Tenure-wise Churn"),
        ("CreditScoreGroup", "Credit Score-wise Churn"),
        ("BalanceGroup", "Balance-wise Churn"),
        ("AnalyticalRiskBand", "Analytical Risk-wise Churn")
    ]

    for column, title in columns:

        if column not in df.columns:
            continue

        fig = churn_bar(df, column, title)
        st.plotly_chart(fig, use_container_width=True)
