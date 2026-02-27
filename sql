SELECT 
    o.order_id,
    c.customer_name,
    c.city,
    o.order_date
FROM orders o
JOIN customers c
ON o.customer_id = c.customer_id;
SELECT 
    order_id,
    quantity,
    selling_price,
    quantity * selling_price AS revenue
FROM order_details;
SELECT 
    SUM(quantity * selling_price) AS total_revenue
FROM order_details;
SELECT 
    p.category,
    SUM(od.quantity * od.selling_price) AS revenue
FROM order_details od
JOIN products p
ON od.product_id = p.product_id
GROUP BY p.category;
SELECT 
    c.customer_name,
    SUM(od.quantity * od.selling_price) AS revenue
FROM customers c
JOIN orders o 
ON c.customer_id = o.customer_id
JOIN order_details od
ON o.order_id = od.order_id
GROUP BY c.customer_name
ORDER BY revenue DESC
LIMIT 5;
SELECT 
    c.customer_name,
    SUM(od.quantity * od.selling_price) AS revenue
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
JOIN order_details od ON o.order_id = od.order_id
GROUP BY c.customer_name;
SELECT 
    order_id,
    SUM(quantity * selling_price) AS revenue,
    CASE 
        WHEN SUM(quantity * selling_price) > 40000 THEN 'High'
        WHEN SUM(quantity * selling_price) BETWEEN 15000 AND 40000 THEN 'Medium'
        ELSE 'Low'
    END AS revenue_category
FROM order_details
GROUP BY order_id;
SELECT 
    c.customer_name,
    SUM(od.quantity * od.selling_price) AS revenue,
    RANK() OVER (ORDER BY SUM(od.quantity * od.selling_price) DESC) AS rank_position
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
JOIN order_details od ON o.order_id = od.order_id
GROUP BY c.customer_name;
SELECT 
    o.order_date,
    SUM(od.quantity * od.selling_price) AS daily_revenue,
    SUM(SUM(od.quantity * od.selling_price)) 
        OVER (ORDER BY o.order_date) AS running_total
FROM orders o
JOIN order_details od 
ON o.order_id = od.order_id
GROUP BY o.order_date
ORDER BY o.order_date;