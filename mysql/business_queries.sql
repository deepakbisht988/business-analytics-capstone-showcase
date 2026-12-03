USE business_analytics;

-- ============================================================
-- AI-POWERED BUSINESS INTELLIGENCE & CUSTOMER ANALYTICS
-- Phase 7: SQL Business Analysis
-- ============================================================

-- Dataset:
-- Customers: 5,000
-- Products: 500
-- Employees: 100
-- Regions: 10
-- Orders: 20,000
-- Order Items: 49,963
-- Payments: 20,000

-- Financial Definitions:
-- Revenue = quantity * unit_price
-- Discount Amount = Revenue * discount_percent / 100
-- Net Sales = Revenue - Discount Amount
-- Cost = quantity * product.unit_cost
-- Profit = Net Sales - Cost
-- Profit Margin = Profit / Net Sales * 100


-- =====================================================================================================
-- QUERY 1: Overall Business Performance
-- =====================================================================================================


SELECT
    COUNT(DISTINCT o.order_id) AS total_orders,
    COUNT(DISTINCT oi.order_item_id) AS total_order_items,
    SUM(oi.quantity) AS total_quantity,
    ROUND(SUM(oi.quantity * oi.unit_price), 2) AS total_revenue,
    ROUND(SUM(oi.quantity * oi.unit_price * oi.discount_percent / 100), 2) AS total_discount,
    ROUND(SUM(oi.quantity * oi.unit_price * (1 - oi.discount_percent / 100)), 2) AS total_net_sales,
    ROUND(SUM(oi.quantity * p.unit_cost), 2) AS total_cost,
    ROUND(SUM(oi.quantity * oi.unit_price * (1 - oi.discount_percent / 100))
        - SUM(oi.quantity * p.unit_cost), 2) AS total_profit,
    ROUND((SUM(oi.quantity * oi.unit_price * (1 - oi.discount_percent / 100))
        - SUM(oi.quantity * p.unit_cost))
        / SUM(oi.quantity * oi.unit_price * (1 - oi.discount_percent / 100))
        *100,2) AS profit_margin_percent
FROM orders o
JOIN order_items oi
    ON o.order_id = oi.order_id
JOIN products p
    ON oi.product_id = p.product_id;






-- =====================================================================================================
-- QUERY 2: Yearly Sales Performance
-- =====================================================================================================

SELECT
    YEAR(o.order_date) AS order_year,
    COUNT(DISTINCT o.order_id) AS total_orders,
    ROUND(SUM(oi.quantity * oi.unit_price * (1 - oi.discount_percent / 100)), 2) AS net_sales,
    ROUND(SUM(oi.quantity * oi.unit_price * (1 - oi.discount_percent / 100))
        - SUM(oi.quantity * p.unit_cost), 2) AS profit,
    ROUND((SUM(oi.quantity * oi.unit_price * (1 - oi.discount_percent / 100))
        - SUM(oi.quantity * p.unit_cost))
        / SUM(oi.quantity * oi.unit_price * (1 - oi.discount_percent / 100)
        ) * 100, 2) AS profit_margin_percent
FROM orders o
JOIN order_items oi
    ON o.order_id = oi.order_id
JOIN products p 
   ON oi.product_id = p.product_id
GROUP BY YEAR(o.order_date)
ORDER BY order_year;



-- =====================================================================================================
-- QUERY 3: Monthly Sales Trend
-- =====================================================================================================


SELECT
    YEAR(o.order_date) AS order_year,
    MONTH(o.order_date) AS order_month_number,
    DATE_FORMAT(o.order_date, '%Y-%m') AS month_label,
    COUNT(DISTINCT o.order_id) AS total_orders,
    ROUND(
        SUM(
            oi.quantity * oi.unit_price
            * (1 - oi.discount_percent / 100)
        ),
        2
    ) AS net_sales,
    ROUND(
        SUM(
            oi.quantity * oi.unit_price
            * (1 - oi.discount_percent / 100)
        )
        -
        SUM(oi.quantity * p.unit_cost),
        2
    ) AS profit
FROM orders o
JOIN order_items oi
    ON o.order_id = oi.order_id
JOIN products p
    ON oi.product_id = p.product_id
GROUP BY
    YEAR(o.order_date),
    MONTH(o.order_date),
    DATE_FORMAT(o.order_date, '%Y-%m')
ORDER BY
    order_year,
    order_month_number;



-- ======================================================================================
-- QUERY 4: Category Performance
-- ======================================================================================


SELECT
    p.category,
    COUNT(DISTINCT o.order_id) AS total_orders,
    COUNT(DISTINCT oi.order_item_id) AS total_order_items,
    SUM(oi.quantity) AS total_quantity,
    ROUND(SUM(oi.quantity * oi.unit_price * (1 - discount_percent / 100)), 2) AS net_sales,
    ROUND(SUM(oi.quantity * p.unit_cost),2) AS total_cost,
    ROUND(SUM(oi.quantity * oi.unit_price * (1 - discount_percent / 100))
        - SUM(oi.quantity * p.unit_cost), 2) AS profit,
    ROUND(100 * (SUM(oi.quantity * oi.unit_price * (1 - discount_percent / 100))
        - SUM(oi.quantity * p.unit_cost))
        / NULLIF(SUM(oi.quantity * oi.unit_price * (1 - discount_percent / 100)), 0)
        , 2) AS profit_margin_percent
FROM order_items oi
JOIN orders o
    ON oi.order_id = o.order_id
JOIN products p
    ON oi.product_id = p.product_id

GROUP BY p.category
ORDER BY net_sales DESC;



-- =====================================================================================
-- QUERY 5: Subcategory Performance
-- =====================================================================================



SELECT
    p.category,
    p.subcategory,
    COUNT(DISTINCT oi.order_item_id) AS total_order_items,
    SUM(oi.quantity) AS total_quantity,
    ROUND(SUM(oi.quantity * oi.unit_price * (1 - discount_percent / 100)), 2) AS net_sales,
    ROUND(SUM(oi.quantity * p.unit_cost),2) AS total_cost,
    ROUND(SUM(oi.quantity * oi.unit_price * (1 - discount_percent / 100))
        - SUM(oi.quantity * p.unit_cost), 2) AS profit,
    ROUND(100 * (SUM(oi.quantity * oi.unit_price * (1 - discount_percent / 100))
        - SUM(oi.quantity * p.unit_cost))
        / NULLIF(SUM(oi.quantity * oi.unit_price * (1 - discount_percent / 100)), 0)
        , 2) AS profit_margin_percent

FROM order_items oi
JOIN products p
    ON oi.product_id = p.product_id

GROUP BY
    p.category,
    p.subcategory

ORDER BY net_sales DESC;



-- ====================================================================================
-- QUERY 6: Top 10 Products by Net Sales
-- ====================================================================================


SELECT
    p.product_id,
    p.product_name,
    p.category,
    p.subcategory,

    SUM(oi.quantity) AS total_quantity,

    COUNT(DISTINCT oi.order_item_id) AS total_order_items,
    ROUND(SUM(oi.quantity * oi.unit_price * (1 - discount_percent / 100)), 2) AS net_sales,
    ROUND(SUM(oi.quantity * oi.unit_price * (1 - discount_percent / 100))
        - SUM(oi.quantity * p.unit_cost), 2) AS profit

FROM order_items oi
JOIN products p
    ON oi.product_id = p.product_id

GROUP BY
    p.product_id,
    p.product_name,
    p.category,
    p.subcategory

ORDER BY net_sales DESC

LIMIT 10; 


-- ==================================================================================================
-- QUERY 7: Top 10 Products by Profit
-- ==================================================================================================


SELECT
    p.product_id,
    p.product_name,
    p.category,
    p.subcategory,

    SUM(oi.quantity) AS total_quantity,

    ROUND(SUM(oi.quantity * oi.unit_price * (1 - discount_percent / 100)), 2) AS net_sales,
    ROUND(SUM(oi.quantity * p.unit_cost), 2) AS total_cost,
    ROUND(SUM(oi.quantity * oi.unit_price * (1 - discount_percent / 100))
        - SUM(oi.quantity * p.unit_cost), 2) AS profit,
    ROUND((SUM(oi.quantity * oi.unit_price * (1 - discount_percent / 100))
        - SUM(oi.quantity * p.unit_cost))
        / SUM(oi.quantity * oi.unit_price * (1 - discount_percent / 100))
        * 100, 2) AS profit_margin_percent

FROM order_items oi
JOIN products p
    ON oi.product_id = p.product_id

GROUP BY
    p.product_id,
    p.product_name,
    p.category,
    p.subcategory

ORDER BY profit DESC

LIMIT 10; 


-- ==========================================================================================
-- QUERY 8: Discount Level Performance
-- ==========================================================================================


SELECT
    oi.discount_percent,

    COUNT(*) AS total_order_items,
    SUM(oi.quantity) AS total_quantity,

    ROUND(SUM(oi.quantity * oi.unit_price), 2) AS revenue,
    ROUND(SUM(oi.quantity * unit_price * discount_percent / 100), 2) AS discount_amount,
    ROUND(SUM(oi.quantity * oi.unit_price * (1 - discount_percent / 100)), 2) AS net_sales,
    ROUND(SUM(oi.quantity * oi.unit_price * (1 - discount_percent / 100))
        - SUM(oi.quantity * p.unit_cost), 2) AS profit,
    ROUND( 100 * (SUM(oi.quantity * oi.unit_price * (1 - discount_percent / 100))
        - SUM(oi.quantity * p.unit_cost))
        / NULLIF(SUM(oi.quantity * oi.unit_price * (1 - discount_percent / 100)), 0)
        , 2) AS profit_margin_percent

FROM order_items oi
JOIN products p
    ON oi.product_id = p.product_id

GROUP BY oi.discount_percent

ORDER BY oi.discount_percent;



-- ============================================================================================
-- QUERY 9: Customer Sales Performance
-- ============================================================================================

SELECT
    c.customer_id,
    c.customer_name,
    c.customer_segment,
    c.city,
    c.state,

    COUNT(DISTINCT o.order_id) AS total_orders,
    SUM(oi.quantity) AS total_quantity,

    ROUND(SUM(oi.quantity * oi.unit_price * (1 - discount_percent / 100)), 2) AS net_sales,
    ROUND(SUM(oi.quantity * oi.unit_price * (1 - discount_percent / 100))
        - SUM(oi.quantity * p.unit_cost), 2) AS profit,
    ROUND(SUM(oi.quantity * oi.unit_price * (1 - discount_percent / 100))
        / COUNT(DISTINCT o.order_id), 2) AS average_order_value

FROM customers c
JOIN orders o
    ON c.customer_id = o.customer_id
JOIN order_items oi
    ON o.order_id = oi.order_id
JOIN products p
    ON oi.product_id = p.product_id

GROUP BY
    c.customer_id,
    c.customer_name,
    c.customer_segment,
    c.city,
    c.state

ORDER BY net_sales DESC;



-- =====================================================================================================
-- QUERY 10: Top 10 Customers by Net Sales
-- =====================================================================================================


SELECT
    c.customer_id,
    c.customer_name,
    c.customer_segment,

    COUNT(DISTINCT o.order_id) AS total_orders,

    ROUND(SUM(oi.quantity * oi.unit_price * (1 - discount_percent / 100)), 2) AS net_sales,
    ROUND(SUM(oi.quantity * oi.unit_price * (1 - discount_percent / 100))
        - SUM(oi.quantity * p.unit_cost), 2) AS profit,
    ROUND(SUM(oi.quantity * oi.unit_price * (1 - discount_percent / 100))
        / COUNT(DISTINCT o.order_id), 2) AS average_order_value

FROM customers c
JOIN orders o
    ON c.customer_id = o.customer_id
JOIN order_items oi
    ON o.order_id = oi.order_id
JOIN products p
    ON oi.product_id = p.product_id

GROUP BY
    c.customer_id,
    c.customer_name,
    c.customer_segment

ORDER BY net_sales DESC

LIMIT 10;



-- ====================================================================================================
-- QUERY 11: Customer Type Performance
-- ====================================================================================================



SELECT
    customer_type,
    COUNT(*) AS total_customers,
    SUM(total_orders) AS total_orders,
    ROUND(SUM(total_net_sales), 2) AS net_sales,
    ROUND(SUM(total_profit), 2) AS profit
FROM
(
    SELECT
        c.customer_id,

        CASE
            WHEN COUNT(DISTINCT o.order_id) = 0 THEN 'No Purchase'
            WHEN COUNT(DISTINCT o.order_id) = 1 THEN 'New'
            ELSE 'Repeat'
        END AS customer_type,

        COUNT(DISTINCT o.order_id) AS total_orders,

        COALESCE(
            SUM(
                oi.quantity * oi.unit_price
                * (1 - oi.discount_percent / 100)
            ),
            0
        ) AS total_net_sales,

        COALESCE(
            SUM(
                oi.quantity * oi.unit_price
                * (1 - oi.discount_percent / 100)
            )
            -
            SUM(oi.quantity * p.unit_cost),
            0
        ) AS total_profit

    FROM customers c
    LEFT JOIN orders o
        ON c.customer_id = o.customer_id
    LEFT JOIN order_items oi
        ON o.order_id = oi.order_id
    LEFT JOIN products p
        ON oi.product_id = p.product_id

    GROUP BY c.customer_id
) customer_summary

GROUP BY customer_type
ORDER BY
    CASE customer_type
        WHEN 'Repeat' THEN 1
        WHEN 'New' THEN 2
        WHEN 'No Purchase' THEN 3
    END;



-- ================================================================================================
-- QUERY 12: Historical Customer Value
-- ================================================================================================


SELECT
    c.customer_id,
    c.customer_name,

    MIN(o.order_date) AS first_order_date,
    MAX(o.order_date) AS last_order_date,

    COUNT(DISTINCT o.order_id) AS total_orders,
    SUM(oi.quantity) AS total_quantity,

    ROUND(SUM(oi.quantity * oi.unit_price * (1 - discount_percent / 100)), 2) AS historical_net_sales,
    ROUND(SUM(oi.quantity * oi.unit_price * (1 - discount_percent / 100))
        - SUM(oi.quantity * p.unit_cost), 2) AS historical_profit

FROM customers c
JOIN orders o
    ON c.customer_id = o.customer_id
JOIN order_items oi
    ON o.order_id = oi.order_id
JOIN products p
    ON oi.product_id = p.product_id

GROUP BY
    c.customer_id,
    c.customer_name

ORDER BY historical_net_sales DESC

LIMIT 20;



-- ===============================================================================================
-- QUERY 13: Regional Performance
-- ===============================================================================================


SELECT
    r.region_id,
    r.region_name,
    r.state,
    r.zone,

    COUNT(DISTINCT o.order_id) AS total_orders,
    SUM(oi.quantity) AS total_quantity,

    ROUND(SUM(oi.quantity * oi.unit_price * (1 - discount_percent / 100)), 2) AS net_sales,
    ROUND(SUM(oi.quantity * p.unit_cost), 2) AS total_cost,
    ROUND(SUM(oi.quantity * oi.unit_price * (1 - discount_percent / 100))
        - SUM(oi.quantity * p.unit_cost), 2) AS profit,
    ROUND((SUM(oi.quantity * oi.unit_price * (1 - discount_percent / 100))
        - SUM(oi.quantity * p.unit_cost))
        / SUM(oi.quantity * oi.unit_price * (1 - discount_percent / 100))
        * 100, 2) AS profit_margin_percent

FROM regions r
JOIN orders o
    ON r.region_id = o.region_id
JOIN order_items oi
    ON o.order_id = oi.order_id
JOIN products p
    ON oi.product_id = p.product_id

GROUP BY
    r.region_id,
    r.region_name,
    r.state,
    r.zone

ORDER BY net_sales DESC;



-- ===================================================================================================
-- QUERY 14: Employee Performance
-- ===================================================================================================


SELECT
    e.employee_id,
    e.employee_name,
    e.department,
    e.designation,

    COUNT(DISTINCT o.order_id) AS total_orders,
    SUM(oi.quantity) AS total_quantity,

    ROUND(SUM(oi.quantity * oi.unit_price * (1 - discount_percent / 100)), 2) AS net_sales,
    ROUND(SUM(oi.quantity * oi.unit_price * (1 - discount_percent / 100))
        - SUM(oi.quantity * p.unit_cost), 2) AS profit,
    ROUND((SUM(oi.quantity * oi.unit_price * (1 - discount_percent / 100))
        - SUM(oi.quantity * p.unit_cost))
        / SUM(oi.quantity * oi.unit_price * (1 - discount_percent / 100))
        * 100, 2) AS profit_margin_percent

FROM employees e
JOIN orders o
    ON e.employee_id = o.employee_id
JOIN order_items oi
    ON o.order_id = oi.order_id
JOIN products p
    ON oi.product_id = p.product_id

GROUP BY
    e.employee_id,
    e.employee_name,
    e.department,
    e.designation

ORDER BY net_sales DESC;



-- =================================================================================================
-- QUERY 15: Payment Method Performance
-- =================================================================================================



SELECT
    payment_method,

    COUNT(*) AS total_transactions,

    ROUND(SUM(amount), 2) AS total_payment_amount,
    ROUND(AVG(amount), 2) AS average_payment_amount,
    ROUND(COUNT(*) * 100 / (SELECT COUNT(*) FROM payments), 2) AS transaction_share_percent

FROM payments

GROUP BY payment_method

ORDER BY total_transactions DESC;



-- =================================================================================================
-- QUERY 16: Payment Status Analysis
-- =================================================================================================


SELECT
    payment_status,

    COUNT(*) AS total_transactions,
    ROUND(SUM(amount), 2) AS total_amount,
    ROUND(COUNT(*) * 100 / (SELECT COUNT(*) FROM payments), 2) AS transaction_share_percent,
    ROUND(SUM(amount) * 100 / (SELECT SUM(amount) FROM payments), 2) AS amount_share_percent

FROM payments

GROUP BY payment_status

ORDER BY total_transactions DESC;



-- =================================================================================================
-- Query 17: Order Status Analysis
-- =================================================================================================


SELECT
    order_status,
    COUNT(*) AS total_orders,
    ROUND(COUNT(*) * 100 / (SELECT COUNT(*) FROM orders), 2) AS order_share_percent

FROM orders

GROUP BY order_status

ORDER BY total_orders DESC;



-- =================================================================================================
-- Query 18: Customer Geographic Performance
-- =================================================================================================


SELECT
    c.state,
    COUNT(DISTINCT c.customer_id) AS total_customers,
    COUNT(DISTINCT o.order_id) AS total_orders,

    ROUND(SUM(oi.quantity * oi.unit_price * (1 - discount_percent / 100)), 2) AS net_sales,
    ROUND(SUM(oi.quantity * oi.unit_price * (1 - discount_percent / 100))
        - SUM(oi.quantity * p.unit_cost), 2) AS profit,
    ROUND((SUM(oi.quantity * oi.unit_price * (1 - discount_percent / 100))
        - SUM(oi.quantity * p.unit_cost))
        / SUM(oi.quantity * oi.unit_price * (1 - discount_percent / 100))
        * 100, 2) AS profit_margin_percent

FROM customers c
JOIN orders o
    ON c.customer_id = o.customer_id
JOIN order_items oi
    ON o.order_id = oi.order_id
JOIN products p
    ON oi.product_id = p.product_id

GROUP BY c.state

ORDER BY net_sales DESC;




-- =================================================================================================
-- Query 19: Average Order Value by Customer Type
-- =================================================================================================



WITH customer_order_summary AS (
    SELECT
        c.customer_id,
        COUNT(DISTINCT o.order_id) AS total_orders
        FROM customers c
        LEFT JOIN orders o
            ON c.customer_id = o.customer_id

        GROUP BY c.customer_id
),
customer_types AS (
    SELECT
        customer_id,
        total_orders,
        CASE
            WHEN total_orders = 0 THEN 'No Purchase'
            WHEN total_orders = 1 THEN 'New'
            ELSE 'Repeat'
        END AS customer_type
    
    FROM customer_order_summary
),
customer_sales AS (
    SELECT
        o.customer_id,
        COUNT(DISTINCT o.order_id) AS total_orders,

        ROUND(SUM(oi.quantity * oi.unit_price * (1 - discount_percent / 100)), 2) AS net_sales

    FROM orders o
    JOIN order_items oi
        ON o.order_id = oi.order_id
    
    GROUP BY o.customer_id
)
SELECT
    ct.customer_type,
    COUNT(*) AS total_customers,
    COALESCE(SUM(cs.total_orders), 0) AS total_orders,
    COALESCE(SUM(cs.net_sales), 0) AS net_sales,

    ROUND(
        COALESCE(SUM(cs.net_sales), 0)
        / NULLIF(COALESCE(SUM(cs.total_orders), 0), 0),
        2
    ) AS  average_order_value

FROM customer_types ct
LEFT JOIN customer_sales cs
    ON ct.customer_id = cs.customer_id

GROUP BY ct.customer_type
ORDER BY average_order_value DESC;



-- =================================================================================================
-- Query 20: Monthly Sales Growth
-- =================================================================================================


WITH monthly_sales AS (
    SELECT
        YEAR(o.order_date) AS order_year,
        MONTH(o.order_date) AS order_month_number,
        DATE_FORMAT(o.order_date, '%Y-%m') AS sales_month,
        ROUND(SUM(oi.quantity * oi.unit_price * (1 - discount_percent / 100)), 2) AS net_sales
    FROM orders o
    JOIN order_items oi
        ON o.order_id = oi.order_id
    GROUP BY
        YEAR(o.order_date),
        MONTH(o.order_date), 
        DATE_FORMAT(o.order_date, '%Y-%m')
)

SELECT
    sales_month,
    net_sales,
    LAG(net_sales) OVER (ORDER BY order_year, order_month_number) AS previous_month_sales,
    ROUND(
        (net_sales - LAG(net_sales) OVER (ORDER BY order_year, order_month_number))
        / NULLIF(LAG(net_sales) OVER (ORDER BY order_year, order_month_number), 0)
        * 100, 2
    ) AS month_over_month_growth_percent

From monthly_sales
ORDER BY order_year, order_month_number;