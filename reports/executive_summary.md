# Executive Summary
## Customer Segmentation & Churn Pattern Analytics in European Banking

### Project Overview

This project analyzes 10,000 European banking customer records to understand customer churn patterns, identify important customer segments, and support data-driven retention decisions.

The project includes data cleaning, exploratory data analysis, customer segmentation, KPI calculation, analytical risk scoring, and an interactive Streamlit dashboard.

### Key Business KPIs

| KPI | Result |
|---|---:|
| Total Customers | 10,000 |
| Churned Customers | 2,037 |
| Retained Customers | 7,963 |
| Overall Churn Rate | 20.37% |
| Retention Rate | 79.63% |

### Most Important Findings

**1. Geography**

Germany has the highest observed churn rate at 32.44%, compared with France at 16.15% and Spain at 16.67%.

**2. Age Group**

Customers aged 46–60 have the highest observed churn rate at 51.12%.

**3. Tenure**

New customers have a churn rate of 21.15%, while long-term customers have a churn rate of 19.67%.

**4. Analytical Risk**

The High risk category contains 890 customers and has a historical churn rate of 58.99%. The Low risk category has a churn rate of 11.90%.

The risk score is rule-based and should not be interpreted as a validated future churn prediction.

### Dashboard Capabilities

- Business KPI cards.
- Interactive customer filters.
- Geography-wise churn charts.
- Age and customer segment analysis.
- Analytical risk explorer.
- Customer ID search.
- CSV and Excel downloads.

### Technology Used

Python, Pandas, NumPy, Plotly, Streamlit, Jupyter Notebook, and Pytest.

### Quality Assurance

Six automated tests passed successfully, covering data validation, KPI calculations, and risk scoring.

### Recommended Business Actions

- Investigate the reasons for higher churn in Germany.
- Examine the needs of customers aged 46–60.
- Monitor customers in the High analytical risk category.
- Improve engagement strategies for inactive customers.
- Review churn indicators regularly.

### Conclusion

The project provides a practical customer churn analytics dashboard and a structured approach to identifying customer segments with higher historical churn. It can help banking teams prioritize further investigation and develop targeted retention initiatives.

**Project Status:** Analytics, dashboard, report exports, and six automated tests completed.

**Important Limitation:** The current risk scoring system is rule-based. A separately trained and validated machine-learning model would be required for predictive churn estimation.