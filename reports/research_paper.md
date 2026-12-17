# Customer Segmentation & Churn Pattern Analytics in European Banking

## Abstract

Customer churn is an important challenge for banking institutions because customer retention directly affects long-term business performance. This project analyzes customer segmentation and churn patterns using a European banking dataset containing 10,000 customer records and 14 attributes.

The study examines churn across geography, age, tenure, credit score, and account balance. It also calculates business performance indicators and introduces a rule-based analytical customer risk scoring approach. An interactive dashboard is developed using Streamlit and Plotly to support data exploration and business decision-making.

The analysis identifies Germany and customers aged 46–60 as segments with comparatively high observed churn rates. The analytical risk categories also show a relationship with historical churn outcomes. The project provides a practical framework for customer churn analysis while recognizing that the rule-based risk score is not a validated prediction model.

**Keywords:** Customer Churn, Customer Segmentation, Banking Analytics, Risk Scoring, Data Visualization, Business Intelligence.

## 1. Introduction

Customer retention is a major concern for financial institutions. Customers may discontinue banking relationships because of dissatisfaction, changing financial needs, service experience, or other factors.

Understanding customer behavior helps banks identify segments with higher observed churn and develop suitable retention strategies.

This project applies data analytics techniques to study customer churn patterns in a European banking dataset. It combines exploratory data analysis, customer segmentation, KPI calculation, analytical risk scoring, and interactive visualization.

## 2. Problem Statement

Banks need to understand which customer groups have higher churn rates and how customer characteristics relate to churn.

The project addresses the following questions:

1. What is the overall customer churn rate?
2. Which geographical region has the highest churn?
3. Which age group has the highest churn?
4. How do tenure, credit score, and balance relate to churn?
5. Can a rule-based analytical score help organize customers into risk categories?
6. How can these findings be presented through an interactive dashboard?

## 3. Objectives

- Analyze customer churn and retention.
- Perform customer segmentation.
- Compare churn rates across customer groups.
- Calculate business KPIs.
- Develop a rule-based analytical risk score.
- Create interactive visualizations.
- Build a Streamlit dashboard.
- Validate important functions through automated tests.

## 4. Dataset Description

The dataset contains 10,000 customer records and 14 columns.

Important attributes include:

- CustomerId: Unique customer identifier.
- CreditScore: Customer credit score.
- Geography: Customer country.
- Gender: Customer gender.
- Age: Customer age.
- Tenure: Duration of customer relationship.
- Balance: Account balance.
- NumOfProducts: Number of banking products.
- HasCrCard: Credit card ownership indicator.
- IsActiveMember: Customer activity indicator.
- EstimatedSalary: Estimated customer salary.
- Exited: Customer churn indicator.
- Year: Dataset year.
- Surname: Customer surname.

The target variable is Exited, where 1 represents churn and 0 represents retention.

## 5. Methodology

### 5.1 Data Loading and Validation

The dataset is loaded using Pandas. Data validation checks required columns and data quality. Duplicate records are removed and missing values are handled during cleaning.

### 5.2 Exploratory Data Analysis

Exploratory analysis is performed to understand customer distributions, numerical attributes, missing values, duplicates, and churn patterns.

### 5.3 Customer Segmentation

Customers are grouped using the following dimensions:

- Geography: France, Germany, Spain.
- Age: Below 30, 30–45, 46–60, 60+.
- Credit Score: Low, Medium, High.
- Tenure: New, Mid-term, Long-term.
- Balance: Zero, Low, High.

### 5.4 KPI Calculation

The project calculates total customers, churned customers, retained customers, churn rate, retention rate, high-value churn, and active customer churn.

### 5.5 Analytical Risk Scoring

A rule-based score is calculated using customer activity, age, number of products, balance, tenure, and geography.

The score is divided into Low, Medium, and High risk categories.

This score is an analytical indicator based on manually defined rules. It is not a machine-learning model or a validated probability of future churn.

### 5.6 Visualization and Dashboard

Plotly is used for interactive charts, while Streamlit provides the dashboard interface. Users can apply filters, explore risk categories, search customers, and download CSV and Excel reports.

## 6. Results and Findings

### 6.1 Overall Churn

- Total customers: 10,000.
- Churned customers: 2,037.
- Retained customers: 7,963.
- Overall churn rate: 20.37%.
- Retention rate: 79.63%.

### 6.2 Geography-wise Churn

| Geography | Customers | Churned | Churn Rate |
|---|---:|---:|---:|
| France | 5,014 | 810 | 16.15% |
| Germany | 2,509 | 814 | 32.44% |
| Spain | 2,477 | 413 | 16.67% |

Germany has the highest observed churn rate among the three countries.

### 6.3 Age-wise Churn

| Age Group | Customers | Churned | Churn Rate |
|---|---:|---:|---:|
| Below 30 | 1,641 | 124 | 7.56% |
| 30–45 | 6,248 | 956 | 15.30% |
| 46–60 | 1,647 | 842 | 51.12% |
| 60+ | 464 | 115 | 24.78% |

The 46–60 age group has the highest observed churn rate.

### 6.4 Tenure-wise Churn

| Tenure Group | Customers | Churned | Churn Rate |
|---|---:|---:|---:|
| New | 2,496 | 528 | 21.15% |
| Mid-term | 3,010 | 625 | 20.76% |
| Long-term | 4,494 | 884 | 19.67% |

The churn rates across tenure groups are relatively close.

### 6.5 Credit Score-wise Churn

| Credit Score Group | Customers | Churned | Churn Rate |
|---|---:|---:|---:|
| Low | 2,362 | 520 | 22.02% |
| Medium | 3,331 | 685 | 20.56% |
| High | 4,307 | 832 | 19.32% |

The Low credit score group has the highest observed churn rate, although the difference between groups is relatively small.

### 6.6 Balance-wise Churn

| Balance Group | Customers | Churned | Churn Rate |
|---|---:|---:|---:|
| Zero | 3,617 | 500 | 13.82% |
| Low | 75 | 26 | 34.67% |
| High | 6,308 | 1,511 | 23.95% |

The Low balance segment has a high observed churn rate, but it contains only 75 customers. This small sample size should be considered when interpreting the result.

### 6.7 Analytical Risk Results

| Risk Category | Customers | Churned | Churn Rate |
|---|---:|---:|---:|
| Low | 4,464 | 531 | 11.90% |
| Medium | 4,646 | 981 | 21.11% |
| High | 890 | 525 | 58.99% |

The High risk category has a substantially higher historical churn rate than the Low risk category. This shows an association between the defined analytical score and observed churn in this dataset. It does not establish predictive accuracy or causation.

## 7. Technology Stack

- Python for application development.
- Pandas and NumPy for data processing.
- Matplotlib and Seaborn for exploratory visualization.
- Plotly for interactive charts.
- Streamlit for dashboard development.
- Jupyter Notebook for analysis.
- Pytest for automated testing.

## 8. Testing and Validation

Six automated tests pass successfully.

The tests cover:
- Dataset validation.
- Missing required columns.
- KPI calculation.
- Risk score column generation.
- Risk score range.
- Risk category validation.

The test execution result is 6 passed.

## 9. Business Recommendations

1. Investigate customer experience and service factors associated with higher churn in Germany.
2. Study the needs and expectations of customers aged 46–60.
3. Monitor customers in the High analytical risk category.
4. Review engagement strategies for inactive customers.
5. Investigate the Low balance segment carefully because its sample size is small.
6. Monitor customer churn KPIs regularly.

These recommendations are areas for further business investigation, not proof of the causes of churn.

## 10. Limitations

- The analysis is based on historical observational data.
- The dataset does not establish why customers churned.
- The risk score uses manually defined rules.
- The risk score is not a validated machine-learning prediction.
- Some segments have relatively small sample sizes.
- Statistical significance and causal relationships have not been established.

## 11. Future Scope

- Train and validate machine-learning churn prediction models.
- Evaluate models using suitable classification metrics.
- Apply explainable AI methods.
- Add automated scheduled reporting.
- Integrate updated customer data.
- Develop customer retention recommendation strategies.

## 12. Conclusion

This project demonstrates how customer segmentation and churn analytics can support banking business analysis. It identifies geographical and demographic segments with higher observed churn rates and presents these findings through an interactive dashboard.

The combination of data validation, exploratory analysis, KPI calculation, analytical risk scoring, visualization, and automated testing provides a structured foundation for further banking analytics work.

Future development can extend this framework with validated predictive models and additional customer behavior data.