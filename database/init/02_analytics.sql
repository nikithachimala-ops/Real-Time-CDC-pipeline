
CREATE TABLE IF NOT EXISTS cdc_orders (
    order_id BIGINT PRIMARY KEY,
    customer_id BIGINT NOT NULL,
    product_name VARCHAR(150) NOT NULL,
    amount NUMERIC(12, 2) NOT NULL,
    order_status VARCHAR(30),
    updated_at TIMESTAMP,
    source_operation VARCHAR(10),
    source_timestamp BIGINT,
    processed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_cdc_orders_customer
ON cdc_orders(customer_id);

CREATE INDEX IF NOT EXISTS idx_cdc_orders_status
ON cdc_orders(order_status);
