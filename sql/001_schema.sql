CREATE TABLE customers (
    customer_id TEXT PRIMARY KEY,
    email TEXT NOT NULL,
    loyalty_tier TEXT,
    created_at TIMESTAMP NOT NULL DEFAULT now()
);

CREATE TABLE products (
    product_id TEXT PRIMARY KEY,
    department TEXT NOT NULL,
    category TEXT NOT NULL,
    unit_price NUMERIC(12, 2) NOT NULL
);

CREATE TABLE orders (
    order_id TEXT PRIMARY KEY,
    customer_id TEXT NOT NULL REFERENCES customers(customer_id),
    store_id TEXT NOT NULL,
    order_ts TIMESTAMP NOT NULL,
    order_status TEXT NOT NULL,
    gross_amount NUMERIC(12, 2) NOT NULL,
    updated_at TIMESTAMP NOT NULL DEFAULT now()
);

CREATE TABLE order_items (
    order_item_id TEXT PRIMARY KEY,
    order_id TEXT NOT NULL REFERENCES orders(order_id),
    product_id TEXT NOT NULL REFERENCES products(product_id),
    quantity INTEGER NOT NULL,
    net_amount NUMERIC(12, 2) NOT NULL
);

CREATE TABLE payments (
    payment_id TEXT PRIMARY KEY,
    order_id TEXT NOT NULL REFERENCES orders(order_id),
    payment_method TEXT NOT NULL,
    payment_status TEXT NOT NULL,
    authorized_amount NUMERIC(12, 2) NOT NULL,
    payment_ts TIMESTAMP NOT NULL
);

CREATE PUBLICATION retail_orders_publication
FOR TABLE customers, products, orders, order_items, payments;
