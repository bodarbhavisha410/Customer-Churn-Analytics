# Customer Segmentation & Churn Pattern Analytics in European Banking

## 1. Project Overview

This project analyzes customer churn patterns in a European banking dataset containing 10,000 customer records.

The objective is to identify customer segments associated with higher churn, understand customer behavior, calculate business KPIs, and develop an interactive analytics dashboard.

The project uses Python, Pandas, NumPy, Plotly, and Streamlit.

## 2. Business Objectives

- Analyze overall customer churn and retention.
- Identify high-churn geographical regions.
- Study churn across age, tenure, credit score, and balance segments.
- Calculate important business performance indicators.
- Develop a rule-based analytical customer risk score.
- Build an interactive Streamlit dashboard.
- Provide downloadable customer analysis reports.

## 3. Dataset Information

- Total records: 10,000
- Total columns: 14
- Geography: France, Germany, Spain
- Target variable: Exited
- Dataset year: 2025

## 4. Technology Stack

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Streamlit
- Scikit-learn
- Jupyter Notebook
- Pytest

## 5. Key Business Findings

- Total customers: 10,000
- Churned customers: 2,037
- Retained customers: 7,963
- Overall churn rate: 20.37%
- Retention rate: 79.63%

### Geography Analysis

- France churn rate: 16.15%
- Germany churn rate: 32.44%
- Spain churn rate: 16.67%

Germany has the highest observed churn rate.

### Age Analysis

The 46–60 age group has the highest observed churn rate at 51.12%.

### Risk Analysis

| Risk Category | Customers | Churn Rate |
|---|---:|---:|
| Low | 4,464 | 11.90% |
| Medium | 4,646 | 21.11% |
| High | 890 | 58.99% |

The risk score is a rule-based analytical indicator and is not a validated prediction of future churn.

## 6. Dashboard Features

- Interactive KPI cards
- Customer segmentation filters
- Geography-wise churn analysis
- Age distribution visualization
- Customer risk explorer
- Customer ID search
- CSV report export
- Excel report export

## 7. Project Structure

```text
Customer-Churn-Analytics/
│
├── config/
├── dashboard/
│   ├── components/
│   └── app.py
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/
│   ├── 01_EDA.ipynb
│   └── 02_Data_Analysis.ipynb
├── reports/
├── src/
├── tests/
├── requirements.txt
└── README.md
```

## 8. How to Run the Project

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Run automated tests:

```bash
pytest -v
```

Launch dashboard:

```bash
streamlit run dashboard/app.py
```

## 9. Testing

Six automated tests currently pass, covering:

- Dataset validation
- Missing required columns
- KPI calculation
- Risk score column generation
- Risk score range
- Risk category validation

## 10. Business Recommendations

- Investigate the reasons behind higher churn in Germany.
- Develop targeted retention strategies for customers aged 46–60.
- Monitor high-risk customers.
- Improve engagement among inactive customers.
- Regularly monitor churn KPIs and customer segments.

## 11. Limitations

- The analysis is based on historical observational data.
- Risk scoring uses manually defined business rules.
- The risk score is not a machine-learning churn prediction model.
- Observed associations do not establish causation.

## 12. Future Scope

- Develop and validate machine-learning churn prediction models.
- Add explainable AI techniques.
- Introduce automated periodic reporting.
- Integrate live banking customer data.
- Build customer retention recommendation systems.

## 13. Conclusion

This project provides an analytical framework for understanding customer churn patterns in European banking. It combines customer segmentation, business KPI analysis, rule-based risk scoring, interactive visualization, and automated testing to support data-driven decision-making.