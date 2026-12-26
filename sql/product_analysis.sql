
USE novacart_analytics;

-- 1. Top 10 Product Categories by Revenue
SELECT
    COALESCE(
        t.product_category_name_english,
        p.product_category_name,
        'unknown'
    ) AS product_category,

    COUNT(DISTINCT oi.order_id) AS total_orders,

    ROUND(SUM(oi.price), 2) AS total_revenue

FROM olist_order_items_dataset oi

JOIN olist_products_dataset p
    ON oi.product_id = p.product_id

LEFT JOIN product_category_name_translation t
    ON p.product_category_name = t.`ï»¿product_category_name`

GROUP BY product_category

ORDER BY total_revenue DESC
LIMIT 10;


-- 2. Top 10 Most Frequently Ordered Products
SELECT
    product_id,
    COUNT(*) AS total_items_sold,
    ROUND(SUM(price), 2) AS total_revenue
FROM olist_order_items_dataset
GROUP BY product_id
ORDER BY total_items_sold DESC
LIMIT 10;
