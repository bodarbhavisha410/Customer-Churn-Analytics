
import streamlit as st

def show_kpis(kpis):

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Customers",
        f'{kpis["customers"]:,}'
    )

    col2.metric(
        "Churned Customers",
        f'{kpis["churned"]:,}'
    )

    col3.metric(
        "Churn Rate",
        f'{kpis["churn_rate"]:.2f}%'
    )

    col4.metric(
        "Retention Rate",
        f'{kpis["retention_rate"]:.2f}%'
    )

    col5, col6 = st.columns(2)

    col5.metric(
        "High-Value Churn",
        f'{kpis["high_value_churn"]:.2f}%'
    )

    col6.metric(
        "Active Member Churn",
        f'{kpis["active_churn_rate"]:.2f}%'
    )