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
