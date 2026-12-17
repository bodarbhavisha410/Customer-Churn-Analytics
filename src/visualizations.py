
import plotly.express as px


def churn_bar(df, column, title):

    summary = (
        df.groupby(column, observed=False)["Exited"]
        .mean()
        .mul(100)
        .reset_index(name="Churn Rate (%)")
    )

    fig = px.bar(
        summary,
        x=column,
        y="Churn Rate (%)",
        title=title,
        text_auto=".2f"
    )

    fig.update_layout(
        template="plotly_white",
        xaxis_title=column,
        yaxis_title="Churn Rate (%)"
    )

    return fig


def age_distribution(df):

    fig = px.histogram(
        df,
        x="Age",
        color="Exited",
        barmode="overlay",
        title="Customer Age Distribution"
    )

    return fig


def geography_chart(df):

    return churn_bar(
        df,
        "Geography",
        "Country-wise Customer Churn"
    )


def tenure_chart(df):

    return churn_bar(
        df,
        "TenureGroup",
        "Churn by Customer Tenure"
    )
