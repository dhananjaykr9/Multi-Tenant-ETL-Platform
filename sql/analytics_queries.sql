-- ============================================================
-- Analytics Queries
-- ============================================================

-- Total Orders
SELECT COUNT(*) AS total_orders
FROM client_data;

-- Total Revenue
SELECT
    ROUND(SUM(order_amount), 2) AS total_revenue
FROM client_data;

-- Orders by Country
SELECT
    country,
    COUNT(*) AS total_orders
FROM client_data
GROUP BY country
ORDER BY total_orders DESC;

-- Revenue by Country
SELECT
    country,
    ROUND(SUM(order_amount), 2) AS total_revenue
FROM client_data
GROUP BY country
ORDER BY total_revenue DESC;

-- Orders by City
SELECT
    city,
    COUNT(*) AS total_orders
FROM client_data
GROUP BY city
ORDER BY total_orders DESC;

-- Orders by Status
SELECT
    order_status,
    COUNT(*) AS total_orders
FROM client_data
GROUP BY order_status
ORDER BY total_orders DESC;

-- Average Order Amount
SELECT
    ROUND(AVG(order_amount), 2) AS average_order_amount
FROM client_data;

-- Top 10 Highest Orders
SELECT
    customer_name,
    country,
    city,
    order_amount
FROM client_data
ORDER BY order_amount DESC
LIMIT 10;

-- Revenue by Client
SELECT
    client_id,
    ROUND(SUM(order_amount), 2) AS total_revenue
FROM client_data
GROUP BY client_id
ORDER BY total_revenue DESC;

-- Daily Orders
SELECT
    DATE(order_timestamp) AS order_date,
    COUNT(*) AS total_orders,
    ROUND(SUM(order_amount), 2) AS total_revenue
FROM client_data
GROUP BY DATE(order_timestamp)
ORDER BY order_date;

-- Currency Distribution
SELECT
    currency,
    COUNT(*) AS total_orders
FROM client_data
GROUP BY currency;

-- Top Customers by Spending
SELECT
    customer_name,
    ROUND(SUM(order_amount), 2) AS total_spent
FROM client_data
GROUP BY customer_name
ORDER BY total_spent DESC
LIMIT 10;