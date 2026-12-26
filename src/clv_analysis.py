import pandas as pd
customers=pd.read_csv("data/olist_customers_dataset.csv")
orders=pd.read_csv("data/olist_orders_dataset.csv")
payments=pd.read_csv("data/olist_order_payments_dataset.csv")
orders["order_purchase_timestamp"]=pd.to_datetime(orders["order_purchase_timestamp"],errors="coerce")
delivered_orders=orders[orders["order_status"]=="delivered"].copy()
order_revenue=payments.groupby("order_id")["payment_value"].sum(min_count=1).reset_index()
#Merge customer information
clv_data=delivered_orders.merge(customers[["customer_id","customer_unique_id"]],on="customer_id",how="left")
#Merge payment information
clv_data=clv_data.merge(order_revenue,on="order_id",how="left")

print("CLV dataset shape:",clv_data.shape)
print("\nMissing customer IDs:")
print(clv_data["customer_unique_id"].isnull().sum())
print("\nMissing payment value:")
print(clv_data["payment_value"].isnull().sum())

#HISTORICAL CUSTOMER LIFETIME VALUE
customer_clv=clv_data.groupby("customer_unique_id").agg(
    Total_spending=("payment_value",lambda x:x.sum(min_count=1)),
    Total_orders=("order_id","nunique"),
    First_purchase=("order_purchase_timestamp","min"),
    Last_purchase=("order_purchase_timestamp","max")
)
print("\nCustomer CLV:")
print(customer_clv.head(10))
print("\nCustomer Summary:")
print(customer_clv["Total_spending"].describe())
print("\nTotal unique customers:")
print(customer_clv.shape[0])
print("\nMissing CLV values:")
print(customer_clv["Total_spending"].isnull().sum())

#CUSTOMER VALUE SEGMENTATION
customer_clv_clean=customer_clv.dropna(subset=["Total_spending"]).copy()
customer_clv_clean["CLV_category"]=pd.qcut(
    customer_clv_clean["Total_spending"].rank(method="first"),
    q=3,
    labels=["Lowvalue","Medium value","High value"])
print("\nCLV category distribution:")
print(customer_clv_clean["CLV_category"].value_counts())
print("\nAverage CLV by category:")
print(customer_clv_clean.groupby("CLV_category",observed=True)["Total_spending"].mean().round(2))

#REVENUE CONTRIBUTION BY CLV CATEGORY
category_revenue=customer_clv_clean.groupby("CLV_category",observed=True)["Total_spending"].sum()
category_percentage=(category_revenue/category_revenue.sum()*100)
print("\nRevenue by CLV category:")
print(category_revenue.round(2))
print("\nRevenue contribution(%):")
print(category_percentage.round(2))

import matplotlib.pyplot as plt
plt.figure(figsize=(9,5))
category_percentage.plot(kind="bar",title="Revenue Contribution by Customer Category")
plt.xlabel("Customer Category")
plt.ylabel("Revenue Contribution(%)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("reports/clv_revenue_contribution.png")
plt.show()

#TOP 10 HIGH VALUE CUSTOMER
top_customers=customer_clv_clean.sort_values(by="Total_spending",ascending=False).head(10)
print("\nTop 10 highest value customers: ")
print(top_customers[["Total_spending","Total_orders"]])