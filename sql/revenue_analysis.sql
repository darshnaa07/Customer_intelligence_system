
USE novacart_analytics;

-- 1. Total Revenue
SELECT
    ROUND(SUM(payment_value), 2) AS total_revenue
FROM olist_order_payments_dataset;


-- 2. Average Order Value
SELECT
    ROUND(AVG(order_payment), 2) AS average_order_value
FROM (
    SELECT
        order_id,
        SUM(payment_value) AS order_payment
    FROM olist_order_payments_dataset
    GROUP BY order_id
) AS order_totals;


-- 3. Top 10 Highest-Value Orders
SELECT
    order_id,
    ROUND(SUM(payment_value), 2) AS order_value
FROM olist_order_payments_dataset
GROUP BY order_id
ORDER BY order_value DESC
LIMIT 10;


-- 4. Monthly Revenue
SELECT
    DATE_FORMAT(o.order_purchase_timestamp, '%Y-%m') AS month,
    ROUND(SUM(p.payment_value), 2) AS monthly_revenue
FROM olist_orders_dataset o
JOIN olist_order_payments_dataset p
    ON o.order_id = p.order_id
GROUP BY month
ORDER BY month;
