-- Order-Level Detail: last 90 days, completed payments, line totals per item
WITH recent_paid_orders AS (
    SELECT o.order_id, o.customer_id, o.order_date
    FROM orders o
    JOIN payments p ON p.order_id = o.order_id
    WHERE p.payment_status = 'Completed'
      AND DATE(o.order_date) >= DATE('now', '-90 day')
)
SELECT
    o.order_id,
    o.order_date,
    c.first_name || ' ' || c.last_name AS customer_full_name,
    p.product_name,
    cat.category_name,
    oi.quantity,
    oi.unit_price,
    oi.quantity * oi.unit_price AS line_total
FROM recent_paid_orders o
JOIN customers c ON c.customer_id = o.customer_id
JOIN order_items oi ON oi.order_id = o.order_id
JOIN products p ON p.product_id = oi.product_id
JOIN categories cat ON cat.category_id = p.category_id
ORDER BY o.order_date DESC;

