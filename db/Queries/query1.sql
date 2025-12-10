-- Customer Order Summary: completed payments, totals, revenue, first/last order per customer
WITH paid_orders AS (
    SELECT o.order_id, o.customer_id, o.order_date
    FROM orders o
    JOIN payments p ON p.order_id = o.order_id
    WHERE p.payment_status = 'Completed'
), revenue_per_order AS (
    SELECT oi.order_id, SUM(oi.quantity * oi.unit_price) AS order_revenue
    FROM order_items oi
    GROUP BY oi.order_id
)
SELECT
    c.customer_id,
    c.first_name || ' ' || c.last_name AS customer_full_name,
    COUNT(DISTINCT po.order_id) AS total_orders,
    COALESCE(SUM(rpo.order_revenue), 0) AS total_revenue,
    MIN(po.order_date) AS first_order_date,
    MAX(po.order_date) AS most_recent_order_date
FROM customers c
JOIN paid_orders po ON po.customer_id = c.customer_id
LEFT JOIN revenue_per_order rpo ON rpo.order_id = po.order_id
GROUP BY c.customer_id, c.first_name, c.last_name
ORDER BY total_revenue DESC;

