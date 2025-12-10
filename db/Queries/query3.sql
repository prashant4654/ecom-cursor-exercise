-- Revenue by Country and Region: completed payments, orders and revenue per geography
WITH paid_orders AS (
    SELECT o.order_id, o.customer_id
    FROM orders o
    JOIN payments p ON p.order_id = o.order_id
    WHERE p.payment_status = 'Completed'
), country_revenue AS (
    SELECT
        c.country_code,
        COUNT(DISTINCT po.order_id) AS total_orders,
        SUM(oi.quantity * oi.unit_price) AS total_revenue
    FROM paid_orders po
    JOIN customers c ON c.customer_id = po.customer_id
    JOIN order_items oi ON oi.order_id = po.order_id
    GROUP BY c.country_code
)
SELECT
    co.country_name,
    co.region,
    cr.total_orders,
    cr.total_revenue
FROM country_revenue cr
JOIN countries co ON co.country_code = cr.country_code
ORDER BY cr.total_revenue DESC;

