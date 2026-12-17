from src.kpi_calculation import churn_by_group
def geography_analysis(df):

    return churn_by_group(
        df,
        "Geography"
    )


def age_analysis(df):

    return churn_by_group(
        df,
        "AgeGroup"
    )


def tenure_analysis(df):

    return churn_by_group(
        df,
        "TenureGroup"
    )


def credit_score_analysis(df):

    return churn_by_group(
        df,
        "CreditScoreGroup"
    )


def balance_analysis(df):

    return churn_by_group(
        df,
        "BalanceGroup"
    )
