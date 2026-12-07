create database customer_order_db;
use customer_order_db;

select * from customer_orders;
-- drop table customer_orders;

-- Top 5 Orders By Amount
SELECT *
FROM customer_orders
ORDER BY order_amount DESC
LIMIT 5;

-- Revenue By Category
SELECT product_category,SUM(order_amount) AS revenue
FROM customer_orders
GROUP BY product_category;

-- Orders By State
SELECT state,COUNT(*) AS total_orders
FROM customer_orders
GROUP BY state;

-- Average Order Value By Segment
SELECT customer_segment,AVG(order_amount) AS avg_order_value
FROM customer_orders
GROUP BY customer_segment;
