import pandas as pd
customer=pd.read_csv("data/olist_customers_dataset.csv")
orders=pd.read_csv("data/olist_orders_dataset.csv")
payments=pd.read_csv("data/olist_order_payments_dataset.csv")

orders["order_purchase_timestamp"]=pd.to_datetime(orders["order_purchase_timestamp"],
                                                  errors="coerce")
delivered_orders=orders[orders["order_status"]=="delivered"].copy()
print("\nDelivered orders shape:")
print(delivered_orders.shape)
print("\nMissing purchase timestamps:")
print(delivered_orders["order_purchase_timestamp"].isnull().sum())

#Calculate total payment for each order
order_revenue=(payments.groupby("order_id")["payment_value"].sum().reset_index())

#Merge delivered orders with customers
rfm_data=delivered_orders.merge(
    customer[["customer_id","customer_unique_id"]],on="customer_id",how="left")

#Merge payment information
rfm_data=rfm_data.merge(
    order_revenue,on="order_id",how="left")

print("\nRFM dataset shape:")
print(rfm_data.shape)
print("\nMissing customer IDs:")
print(rfm_data["customer_unique_id"].isnull().sum())
print("\nMissing payment values:")
print(rfm_data["payment_value"].isnull().sum())
missing_payment=rfm_data[rfm_data["payment_value"].isnull()]
missing_order_id=missing_payment["order_id"].iloc[0]
print("\nPayment records for this orders:")
print(payments[payments["order_id"]==missing_order_id])

#RFM CALCULATIONS
#reference date: one day after latest purchase
snapshot_date=(rfm_data["order_purchase_timestamp"].max()+pd.Timedelta(days=1))

#Calculate recency
recency=rfm_data.groupby("customer_unique_id")["order_purchase_timestamp"].max()
recency=(snapshot_date-recency).dt.days

#Calculate frequency
frequency=rfm_data.groupby("customer_unique_id")["order_id"].nunique()

#Calculate monetory
monetary=rfm_data.groupby("customer_unique_id")["payment_value"].sum(min_count=1)

#COmbine all metrics
rfm=pd.DataFrame({"Recency":recency,
                  "Frequency":frequency,
                  "Monetary":monetary})
print("\nRFM Analysis:")
print(rfm.head())
print("\nRFM Summary:")
print(rfm.describe())
print("\nMissing Monetary values:")
print(rfm["Monetary"].isnull().sum())

#Remove customer with missing monetary value
rfm_clean=rfm.dropna(subset=["Monetary"]).copy()
print("Final RFM Dataset shape:",rfm_clean.shape)
print("Missing values:",rfm_clean.isnull().sum())

#RFM SCORING
#Recency score:lower recency=higher score
rfm_clean["R_score"]=pd.qcut(
    rfm_clean["Recency"].rank(method="first"),5,labels=[5,4,3,2,1]
).astype(int)

#Frequency score:more orders=higher score
rfm_clean["F_score"]=pd.cut(
    rfm_clean["Frequency"],bins=[0,1,2,3,4,float("inf")],labels=[1,2,3,4,5]
).astype(int)

#Monetary score:higher spending=higher score
rfm_clean["M_score"]=pd.qcut(
    rfm_clean["Monetary"].rank(method="first"),5,labels=[1,2,3,4,5]
).astype(int)

#Combine scores
rfm_clean["RFM_score"]=(
    rfm_clean["R_score"].astype(str)
    +rfm_clean["F_score"].astype(str)
    +rfm_clean["M_score"].astype(str)
)
print("\nRFM Scores:")
print(rfm_clean.head(10))
print("\nScore distributions:")
print(rfm_clean[["R_score","F_score","M_score"]].describe())

#CUSTOMER SEGMENTATION
import numpy as np
conditions=[
    (rfm_clean["R_score"]>=4)&
    (rfm_clean["F_score"]>=2)&
    (rfm_clean["M_score"]>=4),

    (rfm_clean["R_score"]>=3)&
    (rfm_clean["F_score"]>=2),

    (rfm_clean["R_score"]<=2)&
    (rfm_clean["F_score"]>=2),

    (rfm_clean["R_score"]>=4)&
    (rfm_clean["F_score"]==1)&
    (rfm_clean["M_score"]>=4),

    (rfm_clean["R_score"]>=4)&
    (rfm_clean["F_score"]==1),

    (rfm_clean["R_score"]<=2)&
    (rfm_clean["F_score"]==1)
]
segments=["Champions","Loyal Customer","At risk","Recent high value","Recent one time","Inactive one time"]
rfm_clean["segments"]=np.select(conditions,segments,default="Mid recency one time")
print("\nCustomer Segment Distribution:")
print(rfm_clean["segments"].value_counts())
print("\nSegment percentages:")
print((rfm_clean["segments"].value_counts(normalize=True)*100).round(2))

#REVENUE ANALYSIS BY CUSTOMER SEGMENT
segment_analysis=rfm_clean.groupby("segments").agg(
    Total_customers=("Monetary","count"),
    Total_revenue=("Monetary","sum"),
    Average_spending=("Monetary","mean"),
    Average_recency=("Recency","mean"),
    Average_frequency=("Frequency","mean")
).round(2)
segment_analysis=segment_analysis.sort_values(by="Total_revenue",ascending=False)
print("\nRevenue Analysis by Customer Segment:")
print(segment_analysis)

import matplotlib.pyplot as plt
plt.figure(figsize=(12,6))
segment_analysis["Total_revenue"].sort_values().plot(kind="bar")
plt.title("Total Revenue by customer segments")
plt.xlabel("Total revenue(R$)")
plt.ylabel("Customer segments")
plt.tight_layout()
plt.savefig("reports/revenue_by_segment.png",dpi=300)
plt.show()

plt.figure(figsize=(10,6))
rfm_clean["segments"].value_counts().plot(kind="bar")
plt.title("Customer distribution by segments")
plt.xlabel("Customer segments")
plt.ylabel("no of Customer")
plt.xticks(rotation=45,ha="right")
plt.tight_layout()
plt.savefig("reports/customer_segment_distribution.png",dpi=300)
plt.show()

rfm_clean.to_csv("data/customer_rfm_segments.csv")
segment_analysis.to_csv("reports/rfm_segment_analysis.csv")
print("RFM Dataset exported successfully!!")

