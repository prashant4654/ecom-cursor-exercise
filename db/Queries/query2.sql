-- Top Products by Revenue: completed payments, derived revenue (qty * price), top 10
WITH paid_orders AS (
    SELECT o.order_id
    FROM orders o
    JOIN payments p ON p.order_id = o.order_id
    WHERE p.payment_status = 'Completed'
), product_sales AS (
    SELECT
        oi.product_id,
        SUM(oi.quantity) AS total_units_sold,
        SUM(oi.quantity * oi.unit_price) AS total_revenue
    FROM order_items oi
    JOIN paid_orders po ON po.order_id = oi.order_id
    GROUP BY oi.product_id
)
SELECT
    p.product_name,
    ps.total_units_sold,
    ps.total_revenue
FROM product_sales ps
JOIN products p ON p.product_id = ps.product_id
ORDER BY ps.total_revenue DESC
LIMIT 10;

