# NovaCart Customer Intelligence Report

## 1. Executive Summary
NovaCart Technologies is an e-commerce company seeking to
understand customer purchasing behaviour, revenue patterns,
customer lifetime value, and retention performance.

This project analyses the Brazilian E-Commerce Public Dataset
using Python, Pandas, NumPy, Matplotlib, Seaborn, and MySQL.

The analysis covers revenue performance, RFM customer
segmentation, historical customer lifetime value, and
cohort-based customer retention.

The objective is to identify valuable customer groups,
understand repeat-purchase behaviour, and provide
data-driven recommendations to improve customer retention
and business performance.

## 2. Business Problem
NovaCart Technologies wants to understand its customer base
and improve business performance.

The company faces several important questions:

1. Which products and categories generate the most revenue?
2. Who are the company's most valuable customers?
3. How frequently do customers make repeat purchases?
4. Which customers are at risk of becoming inactive?
5. How much revenue does each customer segment generate?
6. How well does the company retain customers over time?

The project aims to answer these questions through data
analysis and provide actionable business recommendations.

## 3. Dataset and Methodology
### Dataset

This project uses the Brazilian E-Commerce Public Dataset
by Olist.

The dataset contains information about:
- Customers
- Orders
- Payments
- Order items
- Products
- Sellers
- Reviews
- Geolocation
- Product category translations

### Tools and Technologies

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- MySQL
- SQL
- Git and GitHub

### Methodology

1. Data exploration and quality checks.
2. Data cleaning and preprocessing.
3. Revenue and sales analysis.
4. SQL-based business analysis.
5. RFM customer segmentation.
6. Historical customer lifetime value analysis.
7. Cohort and customer retention analysis.
8. Business insights and recommendations.

The analysis focuses on delivered orders for customer
segmentation, historical value, and retention analysis.

## 4. Revenue Analysis
### Revenue Performance

The analysis of order payments produced the following results:

- Total revenue: R$16,008,872.12
- Average Order Value (AOV): R$160.99
- Number of payment records: 103,886

### Key Findings

1. Credit cards generated the highest payment revenue.
2. Boleto was the second-largest payment method.
3. The highest-value individual orders exceeded R$10,000.
4. Monthly revenue increased substantially during the observed period.

### Business Insights

- Credit cards are the dominant payment method by revenue.
- Understanding high-value orders can help identify premium purchasing behaviour.
- Monitoring monthly revenue can help the business evaluate sales performance.

*Note: Payment records are not the same as unique orders. Revenue figures are based on payment values.*

## 5. Customer Segmentation (RFM)
### RFM Analysis

RFM stands for:

- Recency: How recently a customer made a purchase.
- Frequency: How often a customer purchased.
- Monetary: How much a customer spent.

The analysis identified 7 customer segments across 93,357 customers.

### Customer Segment Distribution

| Customer Segment | Customers |
|---|---:|
| Inactive One-Time | 36,347 |
| Recent One-Time | 21,730 |
| Mid-Recency One-Time | 18,074 |
| Recent High Value | 14,405 |
| At Risk | 996 |
| Champions | 989 |
| Loyal Customers | 816 |

### Key Findings

1. One-time customers represent the largest share of the customer base.
2. Inactive one-time customers contribute the highest historical revenue among the segments.
3. Champions have an average spending of R$371.84.
4. Repeat-purchase behaviour is relatively limited.

### Business Recommendations

- Introduce loyalty programs to encourage repeat purchases.
- Create targeted reactivation campaigns for inactive customers.
- Provide personalized offers to high-value customers.
- Monitor customer purchasing frequency and recency.

## 6. Customer Lifetime Value Analysis
### Historical Customer Lifetime Value

This analysis estimates customer value using the total spending
recorded for each customer during the available dataset period.

### Key Statistics

- Total customers analysed: 93,358
- Average customer spending: R$165.20
- Median customer spending: R$107.78
- Minimum customer spending: R$9.59
- Maximum customer spending: R$13,664.08

### Customer Value Distribution

| Customer Category | Average Spending |
|---|---:|
| Low Value | R$49.91 |
| Medium Value | R$109.66 |
| High Value | R$336.02 |

### Revenue Contribution

| Customer Category | Revenue Contribution |
|---|---:|
| Low Value | 10.07% |
| Medium Value | 22.13% |
| High Value | 67.80% |

### Key Findings

1. The top third of customers by historical spending generated 67.80% of total analysed revenue.
2. High-value customers do not necessarily make frequent purchases.
3. Some of the highest-spending customers placed only one order.

### Business Recommendations

- Develop retention strategies for high-value customers.
- Encourage high-value one-time buyers to purchase again.
- Use personalized promotions to increase repeat purchases.

*Note: This is historical customer value, not predictive CLV. It reflects observed spending during the available dataset period.*

## 7. Cohort and Retention Analysis
### Cohort Analysis

Cohort analysis groups customers according to the month of
their first recorded purchase and tracks their purchasing
activity in subsequent months.

The analysis used delivered orders and identified 23
monthly customer cohorts.

### Key Findings

1. Every cohort begins with a retention rate of 100%.
2. Customer retention drops sharply after the first month.
3. Most customers do not make frequent repeat purchases.
4. Repeat purchasing behaviour is relatively limited in the
   observed dataset.

### Business Recommendations

- Introduce first-time customer loyalty offers.
- Send personalized follow-up emails after purchases.
- Encourage customers to make their second purchase.
- Monitor monthly customer retention.
- Investigate why customers do not return.

*Note: The dataset covers a limited historical period. A customer
with no later recorded purchase should not automatically be
considered permanently churned.*

## 8. Key Business Findings
The analysis of NovaCart's e-commerce data revealed the following:

1. **Revenue:** Total recorded payment revenue was R$16.01 million, with an average order value of R$160.99.

2. **Customer behaviour:** Most customers made only one recorded purchase.

3. **Customer segmentation:** Inactive one-time customers formed the largest RFM segment, with 36,347 customers.

4. **Customer value:** The highest-value third of customers generated 67.80% of analysed historical customer revenue.

5. **Customer retention:** Cohort analysis showed a sharp decline in repeat purchasing after the first month.

6. **Delivery performance:** The on-time delivery rate was 91.89%, highlighting an opportunity to improve logistics.

7. **Payment behaviour:** Credit cards generated the highest payment revenue among the available payment methods.

Overall, the findings suggest that customer retention, repeat purchases, and delivery performance are important opportunities for business improvement.

## 9. Business Recommendations
Based on the analysis, the following actions are recommended
for NovaCart Technologies:

### 1. Improve Customer Retention
- Introduce loyalty and reward programs.
- Offer incentives for second purchases.
- Use personalized follow-up campaigns.

### 2. Retain High-Value Customers
- Provide exclusive offers to high-value customers.
- Monitor their purchasing behaviour.
- Develop personalized customer experiences.

### 3. Reactivate Inactive Customers
- Identify customers who have not purchased recently.
- Send targeted promotional campaigns.
- Test different offers to measure their effectiveness.

### 4. Improve Delivery Performance
- Investigate extremely delayed orders.
- Monitor estimated versus actual delivery dates.
- Work with logistics partners to improve delivery reliability.

### 5. Improve Revenue Performance
- Monitor monthly revenue and average order value.
- Analyse high-performing product categories.
- Evaluate payment-method performance.

### 6. Measure Business Improvements
- Track repeat purchase rate.
- Monitor monthly customer retention.
- Measure customer revenue by segment.
- Evaluate campaign performance through A/B testing.

## 10. Conclusion
This project demonstrates how Python, SQL, and statistical
analysis can be used to transform raw e-commerce data into
meaningful business insights.

The analysis explored revenue performance, customer
segmentation, historical customer lifetime value, and
customer retention.

The findings highlight the importance of retaining
high-value customers, encouraging repeat purchases,
improving delivery performance, and monitoring customer
behaviour.

The project provided practical experience in data cleaning,
exploratory data analysis, SQL querying, customer analytics,
data visualization, and business reporting.

Overall, the analysis provides NovaCart Technologies with
data-driven recommendations to support better customer
relationships and business decisions.