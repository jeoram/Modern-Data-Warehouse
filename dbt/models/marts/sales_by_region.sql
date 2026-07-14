SELECT
    c.region,
    COUNT(DISTINCT o.order_id) AS order_count,
    SUM(o.quantity * o.price) AS revenue
FROM {{ source('raw', 'orders') }} o
JOIN {{ source('raw', 'customers') }} c ON o.customer_id = c.customer_id
GROUP BY c.region
ORDER BY revenue DESC
