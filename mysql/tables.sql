-- =================================================================
-- AI-Powered Business Intelligence & Customer Analytics Platform
-- Phase 2 - Table Creation
-- =================================================================

USE business_analytics;

-- =================================================================
-- 1.REGIONS
-- =================================================================

CREATE TABLE regions (
    region_id INT AUTO_INCREMENT PRIMARY KEY,
    region_name VARCHAR(50) NOT NULL,
    state VARCHAR(100) NOT NULL,
    zone VARCHAR(50) NOT NULL,

    CONSTRAINT uq_regions_name UNIQUE (region_name)
);



-- =================================================================
-- 2.CUSTOMERS 
-- =================================================================

CREATE TABLE customers (
    customer_id INT AUTO_INCREMENT PRIMARY KEY,
    customer_name VARCHAR(150) NOT NULL,
    gender VARCHAR(20),
    date_of_birth DATE,
    city VARCHAR(100),
    state VARCHAR(100),
    region_id INT NOT NULL,
    registration_date DATE NOT NULL,
    customer_segment VARCHAR(50),

    CONSTRAINT fk_customers_region FOREIGN KEY (region_id) REFERENCES regions(region_id)
);



-- =================================================================
-- 3.PRODUCTS
-- =================================================================

CREATE TABLE products (
    product_id INT AUTO_INCREMENT PRIMARY KEY,
    product_name VARCHAR(150) NOT NULL,
    category VARCHAR(100) NOT NULL,
    subcategory VARCHAR(100),
    supplier VARCHAR(100),
    unit_cost DECIMAL(12, 2) NOT NULL,
    selling_price DECIMAL(12, 2) NOT NULL,
    stock_quantity INT NOT NULL,

    CONSTRAINT chk_products_unit_cost CHECK (unit_cost >= 0),

    CONSTRAINT chk_products_selling_price CHECK (selling_price >= 0),

    CONSTRAINT chk_products_stock_quantity CHECK (stock_quantity >= 0)
);


-- =================================================================
-- 4. EMPLOYEES
-- =================================================================

CREATE TABLE employees (
    employee_id INT AUTO_INCREMENT PRIMARY KEY,
    employee_name VARCHAR(150) NOT NULL,
    department VARCHAR(100) NOT NULL,
    designation VARCHAR(100),
    region_id INT NOT NULL,
    joining_date DATE NOT NULL,
    salary DECIMAL(12, 2) NOT NULL,

    CONSTRAINT fk_employees_region_id FOREIGN KEY (region_id) REFERENCES regions(region_id),

    CONSTRAINT chk_employees_salary CHECK (salary >= 0)
);


-- =================================================================
-- 5. ORDERS
-- =================================================================

CREATE TABLE orders (
    order_id INT AUTO_INCREMENT PRIMARY KEY,
    customer_id INT NOT NULL,
    employee_id INT NOT NULL,
    order_date DATE NOT NULL,
    region_id INT NOT NULL,
    order_status VARCHAR(30) NOT NULL,
    shipping_date DATE,
    delivery_date DATE,

    CONSTRAINT fk_orders_customer_id FOREIGN KEY (customer_id) REFERENCES customers(customer_id),

    CONSTRAINT fk_orders_employee_id FOREIGN KEY (employee_id) REFERENCES employees(employee_id),

    CONSTRAINT fk_orders_region_id FOREIGN KEY (region_id) REFERENCES regions(region_id),

    CONSTRAINT chk_orders_order_status CHECK (order_status IN('Completed', 'Pending', 'Cancelled', 'Shipped', 'Returned')),

    CONSTRAINT chk_orders_shipping_date CHECK (shipping_date IS NULL OR shipping_date > order_date),

    CONSTRAINT chk_orders_delivery_date CHECK (delivery_date IS NULL OR delivery_date > order_date)
);


-- =================================================================
-- 6. ORDER ITEMS
-- =================================================================

CREATE TABLE order_items (
    order_item_id INT AUTO_INCREMENT PRIMARY KEY,
    order_id INT NOT NULL,
    product_id INT NOT NULL,
    quantity INT NOT NULL,
    unit_price DECIMAL(12, 2) NOT NULL,
    discount_percent DECIMAL(5, 2) NOT NULL DEFAULT 0.00,

    CONSTRAINT fk_order_items_order_id FOREIGN KEY (order_id) REFERENCES orders(order_id),

    CONSTRAINT fk_order_items_product_id FOREIGN KEY (product_id) REFERENCES products(product_id),

    CONSTRAINT chk_order_items_quantity CHECK (quantity > 0),

    CONSTRAINT chk_order_items_unit_price CHECK (unit_price >= 0),

    CONSTRAINT chk_order_items_discount_percent CHECK (discount_percent >= 0 AND discount_percent <= 100)
);


-- =================================================================
-- 7. PAYMENTS
-- =================================================================

CREATE TABLE payments (
    payment_id INT AUTO_INCREMENT PRIMARY KEY,
    order_id INT NOT NULL,
    payment_date DATE NOT NULL,
    payment_method VARCHAR(50) NOT NULL,
    payment_status VARCHAR(30) NOT NULL,
    amount DECIMAL(12, 2) NOT NULL,

    CONSTRAINT uq_payments_order_id UNIQUE (order_id),

    CONSTRAINT fk_payments_order_id FOREIGN KEY (order_id) REFERENCES orders(order_id),

    CONSTRAINT chk_payments_amount CHECK (amount >= 0),

    CONSTRAINT chk_payments_payment_method CHECK (payment_method IN('Credit Card', 'Debit Card', 'UPI', 'Net Banking', 'Cash on Delivery', 'Wallet')),

    CONSTRAINT chk_payments_payment_status CHECK (payment_status IN('Successful', 'Pending', 'Failed', 'Refunded'))
);
