
import sys
from pathlib import Path
from io import BytesIO

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

import streamlit as st
import pandas as pd

from src.data_cleaning import load_data, clean_data
from src.segmentation import add_segments
from src.risk_scoring import add_analytical_risk_score
from src.kpi_calculation import calculate_kpis

from dashboard.components.filters import apply_filters
from dashboard.components.charts import show_charts


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="European Bank Churn Analytics",
    page_icon="🏦",
    layout="wide"
)

st.title("🏦 European Banking Customer Analytics")

st.markdown(
    "### Customer Segmentation & Churn Pattern Analysis"
)

st.caption(
    "Business intelligence dashboard | "
    "Risk score is an analytical indicator, not a prediction."
)


# --------------------------------------------------
# DATA LOADING
# --------------------------------------------------

@st.cache_data
def get_customer_data():

    df = load_data()
    df = clean_data(df)
    df = add_segments(df)
    df = add_analytical_risk_score(df)

    return df


try:
    df = get_customer_data()

except Exception as error:
    st.error(f"Dataset loading failed: {error}")
    st.stop()


# --------------------------------------------------
# SIDEBAR FILTERS
# --------------------------------------------------

st.sidebar.title("🏦 Dashboard Controls")

filtered_df = apply_filters(df)

if filtered_df.empty:
    st.warning("No customers match the selected filters.")
    st.stop()


# --------------------------------------------------
# KPI SECTION
# --------------------------------------------------

st.header("📊 Business Performance KPIs")

kpis = calculate_kpis(filtered_df)

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Customers",
    f"{kpis['customers']:,}"
)

col2.metric(
    "Churned Customers",
    f"{kpis['churned']:,}"
)

col3.metric(
    "Churn Rate",
    f"{kpis['churn_rate']:.2f}%"
)

col4.metric(
    "Retention Rate",
    f"{kpis['retention_rate']:.2f}%"
)

col5, col6 = st.columns(2)

col5.metric(
    "High-Value Churn",
    f"{kpis['high_value_churn']:.2f}%"
)

col6.metric(
    "Active Customer Churn",
    f"{kpis['active_churn_rate']:.2f}%"
)

st.divider()


# --------------------------------------------------
# CHURN VISUALIZATIONS
# --------------------------------------------------

st.header("📈 Customer Churn Insights")

show_charts(filtered_df)

st.divider()


# --------------------------------------------------
# RISK EXPLORER
# --------------------------------------------------

st.header("🎯 Customer Analytical Risk Explorer")

risk_option = st.selectbox(
    "Select Risk Category",
    ["All", "Low", "Medium", "High"]
)

if risk_option == "All":

    risk_df = filtered_df.copy()

else:

    risk_df = filtered_df[
        filtered_df["AnalyticalRiskBand"].astype(str)
        == risk_option
    ].copy()

st.write(
    f"Customers in selected risk category: {len(risk_df):,}"
)

# Customer search

customer_search = st.text_input(
    "Search Customer by Customer ID"
)

if customer_search.strip():

    risk_df = risk_df[
        risk_df["CustomerId"].astype(str).str.contains(
            customer_search.strip(),
            regex=False
        )
    ]

display_columns = [
    "CustomerId",
    "Geography",
    "Gender",
    "Age",
    "Balance",
    "IsActiveMember",
    "Exited",
    "AnalyticalRiskScore",
    "AnalyticalRiskBand"
]

st.dataframe(
    risk_df[display_columns],
    use_container_width=True,
    hide_index=True
)


# --------------------------------------------------
# EXPORT REPORTS
# --------------------------------------------------

st.header("📥 Download Customer Reports")

csv_data = risk_df.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label="Download CSV Report",
    data=csv_data,
    file_name="customer_churn_analysis.csv",
    mime="text/csv"
)


# Excel export

excel_buffer = BytesIO()

with pd.ExcelWriter(
    excel_buffer,
    engine="openpyxl"
) as writer:

    risk_df.to_excel(
        writer,
        sheet_name="Customer Analysis",
        index=False
    )

    pd.DataFrame([kpis]).to_excel(
        writer,
        sheet_name="Business KPIs",
        index=False
    )

st.download_button(
    label="Download Excel Report",
    data=excel_buffer.getvalue(),
    file_name="customer_churn_analysis.xlsx",
    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
)


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.success(
    "European Banking Customer Analytics Dashboard Loaded Successfully!"
)

st.caption(
    "Project: Customer Segmentation & Churn Pattern Analytics in European Banking"
)
