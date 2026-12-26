import pandas as pd

customer=pd.read_csv("data/olist_customers_dataset.csv")
print(customer.head(15))
print("Dataset shape:",customer.shape)
customer.info()
print("\nMissing Values:")
print(customer.isnull().sum())
print("\nDuplicated Records:")
print(customer.duplicated().sum())
print("\nUnique Customers IDs")
print(customer["customer_id"].nunique())
#How many individual customers have purchased from our platform?
print(customer["customer_unique_id"].nunique())

#MULTI TABLE DATASET INVESTIGATION
#How are customer orders,products,and payments recorded?

orders=pd.read_csv("data/olist_orders_dataset.csv")
payments=pd.read_csv("data/olist_order_payments_dataset.csv")
items=pd.read_csv("data/olist_order_items_dataset.csv")

#INFORMATION FROM ORDER DATASET
print("\n---ORDERS DATASETS---")
print(orders.head())
print("Shapes:",orders.shape)
orders.info()
print("Missing value:")
print(orders.isnull().sum())
print("Duplicates:")
print(orders.duplicated().sum())

#INFORMATION FROM PAYMENT DATASET
print("\n---ORDER PAYMENT DATASET---")
print(payments.head())
print("Shapes:",payments.shape)
payments.info()
print("Missing value:")
print(payments.isnull().sum())
print("Duplicates:")
print(payments.duplicated().sum())

#INFORMATION FROM ITEMS DATASET
print("\n---ORDER ITEMS DATASET---")
print(items.head())
print("Shapes:",items.shape)
items.info()
print("Missing value:")
print(items.isnull().sum())
print("Duplicates:")
print(items.duplicated().sum())

#Are missing delivery dates related to order status?
print("\nMissing values by order status:")
print(
    orders.groupby("order_status")[
        ["order_approved_at",
         "order_delivered_carrier_date",
         "order_delivered_customer_date"]
    ].apply(lambda x:x.isnull().sum())
)

#what percentage of orders have missing delivery dates within each order status?
status_analysis=orders.groupby("order_status").agg(
    total_orders=("order_id","count"),
    missing_approved=("order_approved_at",lambda x:x.isnull().sum()),
    missing_carrier=("order_delivered_carrier_date",lambda x:x.isnull().sum()),
    missing_customer_delivery=("order_delivered_customer_date",lambda x:x.isnull().sum())
)
status_analysis["customer_delivery_missing_%"]=(
    status_analysis["missing_customer_delivery"]/status_analysis["total_orders"]*100
)
print("\nOrder status analysis:")
print(status_analysis)

#Investigate delivered orders with missing delivery dates
delivery_missing=orders[
    (orders["order_status"]=="delivered")&
    (orders["order_delivered_customer_date"].isnull())
]
print("\nDelivered orders with missing customer delivery dates:")
print(delivery_missing[
    ["order_id","order_status","order_approved_at","order_delivered_carrier_date","order_delivered_customer_date"]
])
print("Total affected orders:",len(delivery_missing))

#Investigate missing carrier dates among delivery orders
print("\nMissing dates among affected delivery orders:")
print(delivery_missing[["order_approved_at","order_delivered_carrier_date","order_delivered_customer_date"]].isnull().sum())

#_Findings
#1.Canceled orders mostly have missing delivery dates.
# 2.Processing and invoice orders have missing delivery dates.
# 3.Shipped orders have no customer delivery timestamps.
# 4.Eight delivered orders have missing customer delivery timestamps.
# 5.One of these eight also has a missing carrier timestamp.

#Are our order date column stored in correct format?
date_columns=["order_purchase_timestamp",
"order_approved_at",
"order_delivered_carrier_date",
"order_delivered_customer_date",
"order_estimated_delivery_date"]
print("\nDate column data types:")
print(orders[date_columns].dtypes) 
print(orders[date_columns].head())

#convert objects columns into datetime format
for col in date_columns:
    orders[col]=pd.to_datetime(orders[col],errors="coerce")
print("\nUpdated date column data types:")
print(orders[date_columns].dtypes)

print("\nMissing value after conversion:")
print(orders[date_columns].isnull().sum())

#Calculate delivery time in days
orders["delivery_time_days"]=(
    orders["order_delivered_customer_date"]-orders["order_purchase_timestamp"]
).dt.total_seconds()/86400
print("\nDelivery time analysis:")
print(orders["delivery_time_days"].describe())

#Investigate orders taking more than 30 days
delayed_orders=orders[orders["delivery_time_days"]>30]
print("\nOrder taking more than 30 days:")
print("Total delayed orders:",len(delayed_orders))
print("\nDelivery time statistics:")
print(delayed_orders["delivery_time_days"].describe())

#Find the 10 largest delivery times
longest_deliveries=orders.nlargest(10,"delivery_time_days")
print("\nTop 10 longest deliveries:")
print(longest_deliveries[
    ["order_id","order_status","order_purchase_timestamp","order_delivered_customer_date","delivery_time_days"]
])

#Compare actual and estimated delivery dates
longest_deliveries["delivery_delay_days"]=(longest_deliveries["order_delivered_customer_date"]-longest_deliveries[
    "order_estimated_delivery_date"]
).dt.total_seconds()/86400
print("\nActual vs Estimated delivery:")
print(longest_deliveries[
    ["order_id","order_purchase_timestamp","order_estimated_delivery_date","order_delivered_customer_date","delivery_time_days",
     "delivery_delay_days"]
])

# Average delivery time: 12.56 days
# Median delivery time: 10.22 days
# Orders taking more than 30 days: 4553
# Average delivery time of delayed orders: 41.63 days
# Maximum delivery times: 209.63 days

#Consider only delivered orders with both dates available
valid_delivery=orders[(orders["order_status"]=="delivered")&(orders["order_delivered_customer_date"].notnull())&
                      (orders["order_estimated_delivery_date"].notnull())].copy()

#Identify on-time delivery
valid_delivery["on-time"]=(
    valid_delivery["order_delivered_customer_date"]<=valid_delivery["order_estimated_delivery_date"]
)
#Calculate KPI
on_time_orders=valid_delivery["on-time"].sum()
total_orders=len(valid_delivery)
on_time_percentage=(on_time_orders/total_orders)*100
print("\n---ON_TIME DELIVERY PERFORMANCE---")
print("Total eligible orders:",total_orders)
print("On time orders:",on_time_orders)
print("Late orders:",total_orders-on_time_orders)
print("On-time delivery rate:",round(on_time_percentage,2),"%")

#ON TIME DELIVERY KPI
#eligible orders:96470
#On time orders:88644
#Late orders:7826
#On time delivery rate:91.89%
#Late delivery rate:8.11%

#Calculate total payment for each order
order_revenue=payments.groupby("order_id")["payment_value"].sum()
print(order_revenue.head(10))
print(order_revenue.describe())
total_revenue=order_revenue.sum()
average_order_value=order_revenue.mean()
zero_payment_orders=(order_revenue==0).sum()
print("Total revenue:",round(total_revenue,2))
print("Average order value:",round(average_order_value,2))
print("Zero payment orders:",zero_payment_orders)

#find 10 highest value orders
top_orders=order_revenue.sort_values(ascending=False).head(10)
print("\n---TOP ORDER REVENUE---")
print(top_orders)

#Merge order dates with revenue
revenue_df=orders[["order_id","order_purchase_timestamp"]].merge(
    order_revenue.rename("revenue"),
    on="order_id",
    how="left")
#Group revenue by month
revenue_df["month"]=(
    revenue_df["order_purchase_timestamp"].dt.to_period("M")
)
monthly_revenue=revenue_df.groupby("month")["revenue"].sum()
print("\n---MONTHLY REVENUE---")
print(monthly_revenue)

import matplotlib.pyplot as plt
plt.figure(figsize=(12,5))
plt.plot(monthly_revenue.index.astype(str),
    monthly_revenue.values,
    marker="o"
)
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue(R$)")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.savefig("reports/monthly_revenue.png")
plt.show()

print("customers:",customer.shape)
print("orders:",orders.shape)
print("payments:",payments.shape)
print("\nCustomer columns:")
print(customer.columns.tolist())
print("\nOrders columns:")
print(orders.columns.tolist())
print("\nPayments columns:")
print(payments.columns.tolist())



