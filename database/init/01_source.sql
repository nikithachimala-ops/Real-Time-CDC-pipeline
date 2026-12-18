
CREATE TABLE IF NOT EXISTS customers (
    customer_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    customer_name VARCHAR(100) NOT NULL,
    email VARCHAR(150) UNIQUE NOT NULL,
    city VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS orders (
    order_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    customer_id BIGINT NOT NULL REFERENCES customers(customer_id),
    product_name VARCHAR(150) NOT NULL,
    amount NUMERIC(12, 2) NOT NULL,
    order_status VARCHAR(30) DEFAULT 'PENDING',
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO customers (customer_name, email, city)
VALUES
    ('Rahul Sharma', 'rahul@example.com', 'Hyderabad'),
    ('Priya Reddy', 'priya@example.com', 'Bengaluru'),
    ('Arjun Kumar', 'arjun@example.com', 'Chennai');

INSERT INTO orders (customer_id, product_name, amount, order_status)
VALUES
    (1, 'Laptop', 65000.00, 'CONFIRMED'),
    (2, 'Smartphone', 25000.00, 'PENDING'),
    (3, 'Headphones', 3500.00, 'SHIPPED');
