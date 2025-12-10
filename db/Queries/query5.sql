-- Payment Method Performance: completed payments, transactions and revenue per method
WITH completed_payments AS (
    SELECT p.payment_id, p.payment_method, p.order_id
    FROM payments p
    WHERE p.payment_status = 'Completed'
), revenue_per_payment AS (
    SELECT
        cp.payment_method,
        oi.order_id,
        SUM(oi.quantity * oi.unit_price) AS revenue
    FROM completed_payments cp
    JOIN order_items oi ON oi.order_id = cp.order_id
    GROUP BY cp.payment_method, oi.order_id
)
SELECT
    payment_method,
    COUNT(DISTINCT order_id) AS total_transactions,
    SUM(revenue) AS total_revenue
FROM revenue_per_payment
GROUP BY payment_method
ORDER BY total_revenue DESC;

