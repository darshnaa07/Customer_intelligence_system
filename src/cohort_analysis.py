import pandas as pd
import numpy as np
customers=pd.read_csv("data/olist_customers_dataset.csv")
orders=pd.read_csv("data/olist_orders_dataset.csv")
orders["order_purchase_timestamp"]==pd.to_datetime(orders["order_purchase_timestamp"])
delivery_orders=orders[orders["order_status"]=="delivered"].copy()
cohort_data=delivery_orders.merge(customers[["customer_id","customer_unique_id"]],on="customer_id",how="left")
cohort_data["order_purchase_timestamp"]=pd.to_datetime(cohort_data["order_purchase_timestamp"],errors="coerce")
print("Cohort dataset shape:")
print(cohort_data.shape)
print("\nMissing customer IDs:")
print(cohort_data["customer_unique_id"].isnull().sum())
print("\nFirst five records:")
print(cohort_data.head())

#Calculate Purchase month
cohort_data["order_month"]=(cohort_data["order_purchase_timestamp"].dt.to_period("M"))

#Finding each customer's first purchase month
cohort_data["cohort_month"]=(cohort_data.groupby("customer_unique_id")["order_month"].transform("min"))
print("\nCohort month results:")
print(cohort_data[["customer_unique_id","order_month","cohort_month"]].head(10))
print("\nUnique cohort months:")
print(cohort_data["cohort_month"].nunique())

#cohort_index
cohort_data["cohort_index"]=((
    cohort_data["order_month"].dt.year-cohort_data["cohort_month"].dt.year)*12
    +(cohort_data["order_month"].dt.month-cohort_data["cohort_month"].dt.month)+1)
print("Cohort index results:")
print(cohort_data[["customer_unique_id","order_month","cohort_month","cohort_index"]].head(10))

cohort_counts=cohort_data.groupby(["cohort_month","cohort_index"])["customer_unique_id"].nunique().reset_index()
cohort_table=cohort_counts.pivot(index="cohort_month",columns="cohort_index",values="customer_unique_id")
print("Cohort retention counts:")
print(cohort_table)

cohort_retention=cohort_table.divide(cohort_table.iloc[:,0],axis=0)*100
cohort_retention=cohort_retention.round(2)
print("Cohort retention percentage:")
print(cohort_retention)

import matplotlib.pyplot as plt
import seaborn as sns
plt.figure(figsize=(16,10))
sns.heatmap(cohort_retention,annot=True,fmt=".1f",cmap="YlGnBu",linewidths=0.5)
plt.title("Customer Cohort Retention Analysis")
plt.xlabel("Months since First purchase")
plt.ylabel("Customer Acquisition Month")
plt.tight_layout()
plt.savefig("reports/Cohort_retention_Heatmap.png")
plt.show()

# COHORT RETENTION FINDINGS
# 1. All cohorts start with 100% retention.
# 2. Customer retention drops sharply after the first month.
# 3. Most customers do not make frequent repeat purchases.
# 4. The business should investigate why repeat purchases are low.

# BUSINESS RECOMMENDATIONS
# 1. Introduce customer loyalty programs.
# 2. Offer personalised discounts to first-time buyers.
# 3. Use email campaigns to encourage repeat purchases.
# 4. Monitor monthly customer retention.