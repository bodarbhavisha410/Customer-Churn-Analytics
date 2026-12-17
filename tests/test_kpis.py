
import pandas as pd

from src.kpi_calculation import calculate_kpis

def test_kpi_calculation():

    df = pd.DataFrame({

        "Exited": [0, 1, 0, 1],

        "Balance": [100, 200, 300, 400],

        "IsActiveMember": [1, 0, 1, 0]

    })

    result = calculate_kpis(df)

    assert result["customers"] == 4

    assert result["churned"] == 2

    assert result["retained"] == 2

    assert result["churn_rate"] == 50

    assert result["retention_rate"] == 50