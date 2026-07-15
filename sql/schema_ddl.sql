-- Project SQL schema definitions for raw and analytics tables

CREATE SCHEMA IF NOT EXISTS raw;
CREATE SCHEMA IF NOT EXISTS analytics;

CREATE TABLE IF NOT EXISTS raw.orders (
    order_id integer,
    customer_id integer,
    order_date date,
    product_id integer,
    quantity integer,
    price numeric(10,2)
);

CREATE TABLE IF NOT EXISTS raw.customers (
    customer_id integer,
    customer_name text,
    region text
);

CREATE TABLE IF NOT EXISTS raw.products (
    product_id integer,
    product_name text,
    category text
);

CREATE TABLE IF NOT EXISTS raw.stackoverflow_survey (
    respondent_id integer,
    country text,
    developer_type text,
    years_coding text,
    employment text,
    remote_work text,
    salary numeric
);

CREATE TABLE IF NOT EXISTS analytics.sales_by_region AS
SELECT
    c.region,
    COUNT(DISTINCT o.order_id) AS order_count,
    SUM(o.quantity * o.price) AS revenue
FROM raw.orders o
JOIN raw.customers c ON o.customer_id = c.customer_id
GROUP BY c.region
ORDER BY revenue DESC;
