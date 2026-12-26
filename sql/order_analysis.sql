
USE novacart_analytics;

-- 1. Order Status Analysis
SELECT
    order_status,
    COUNT(*) AS total_orders
FROM olist_orders_dataset
GROUP BY order_status
ORDER BY total_orders DESC;


-- 2. Delivery Rate and Cancellation Rate
SELECT
    ROUND(
        SUM(order_status = 'delivered') * 100.0 / COUNT(*), 2
    ) AS delivery_rate,

    ROUND(
        SUM(order_status = 'canceled') * 100.0 / COUNT(*), 2
    ) AS cancellation_rate
FROM olist_orders_dataset;


-- 3. Delivery Performance
SELECT
    COUNT(*) AS delivered_orders,
    SUM(
        order_delivered_customer_date <= order_estimated_delivery_date
    ) AS on_time_orders,
    ROUND(
        SUM(
            order_delivered_customer_date <= order_estimated_delivery_date
        ) * 100.0 / COUNT(*), 2
    ) AS on_time_delivery_rate
FROM olist_orders_dataset
WHERE order_status = 'delivered'
  AND order_delivered_customer_date IS NOT NULL
  AND order_estimated_delivery_date IS NOT NULL;
