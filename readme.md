# NovaCart Customer Intelligence & Lifetime Value Analytics System

## Project Overview

This project analyses e-commerce customer data to understand purchasing behaviour, revenue performance, customer segmentation, historical customer lifetime value (CLV), and customer retention.

The project simulates a real-world business analytics assignment for **NovaCart Technologies**, an e-commerce company seeking to make data-driven decisions.

## Business Objectives

- Analyse overall revenue and sales performance.
- Identify valuable customer segments using RFM analysis.
- Estimate historical customer lifetime value.
- Understand customer purchasing and retention patterns.
- Evaluate delivery performance.
- Generate actionable business recommendations.

## Dataset

**Brazilian E-Commerce Public Dataset by Olist**

The dataset contains information about:
- Customers
- Orders
- Payments
- Products
- Order items
- Sellers
- Reviews
- Geolocation
- Product category translations

## Tools & Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- MySQL
- SQL
- Git and GitHub

## Project Workflow

1. Data exploration and quality assessment
2. Data cleaning and preprocessing
3. Revenue and sales analysis
4. SQL-based business analysis
5. RFM customer segmentation
6. Historical customer lifetime value analysis
7. Cohort and customer retention analysis
8. Business reporting and recommendations

## Key Business Findings

| Metric | Result |
|---|---:|
| Total payment revenue | R$16,008,872.12 |
| Average order value | R$160.99 |
| Customers analysed in RFM | 93,357 |
| RFM customer segments | 7 |
| High-value customer revenue contribution | 67.80% |
| On-time delivery rate | 91.89% |

### RFM Segmentation

The analysis identified seven customer segments, including Champions, Loyal Customers, At Risk, Recent High Value, Recent One-Time, Mid-Recency One-Time, and Inactive One-Time customers.

### Historical Customer Lifetime Value

The highest-value third of customers generated 67.80% of analysed historical customer revenue.

### Customer Retention

Cohort analysis showed a sharp decline in repeat purchasing after the first month.

## Visualizations

The project includes:
- Monthly revenue trend
- Customer segment distribution
- Revenue by customer segment
- Historical CLV revenue contribution
- Cohort retention heatmap

See the `reports/` folder for the charts.

## Business Recommendations

- Introduce customer loyalty and reward programs.
- Encourage first-time buyers to make repeat purchases.
- Develop reactivation campaigns for inactive customers.
- Provide personalized offers to high-value customers.
- Improve delivery reliability.
- Monitor customer retention and revenue performance.

## Project Structure

```text
customer-intelligence-system/
├── data/
│   ├── raw/
│   └── processed/
├── src/
├── sql/
├── reports/
├── requirements.txt
└── README.md
```

## How to Run

1. Clone this repository.
2. Install the required Python libraries:

```bash
pip install -r requirements.txt
```

3. Place the original dataset CSV files inside `data/`.
4. Run the analysis scripts from the project root directory.

## Important Note

Customer lifetime value in this project represents historical observed spending, not predictive CLV.

Customer segmentation, CLV, and cohort analysis focus on delivered orders during the available dataset period.

## Conclusion

This project demonstrates practical skills in Python, SQL, exploratory data analysis, customer analytics, data visualization, and business reporting.

It transforms raw e-commerce data into actionable insights that can support customer retention strategies and business decision-making.

## Author

**Data Analytics Portfolio Project**

