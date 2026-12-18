
-- 1. View all processed CDC records
SELECT
    order_id,
    customer_id,
    product_name,
    amount,
    order_status,
    source_operation,
    processed_at
FROM cdc_orders
ORDER BY order_id;


-- 2. Count total processed orders
SELECT COUNT(*) AS total_processed_orders
FROM cdc_orders;


-- 3. Analyze orders by status
SELECT
    order_status,
    COUNT(*) AS total_orders,
    SUM(amount) AS total_revenue
FROM cdc_orders
GROUP BY order_status
ORDER BY order_status;


-- 4. Calculate overall revenue
SELECT
    SUM(amount) AS total_revenue,
    AVG(amount) AS average_order_value,
    MIN(amount) AS minimum_order_value,
    MAX(amount) AS maximum_order_value
FROM cdc_orders;


-- 5. Check CDC operation types
SELECT
    source_operation,
    COUNT(*) AS event_count
FROM cdc_orders
GROUP BY source_operation
ORDER BY source_operation;
