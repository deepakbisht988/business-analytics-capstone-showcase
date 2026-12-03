# Phase 2 — Data Model & Database Schema

## 1. Purpose

This phase defines the data model and relational database structure for the AI-Powered Business Intelligence & Customer Analytics Platform.

The database will provide the foundation for data generation, data cleaning, exploratory analysis, statistical analysis, SQL analysis, Power BI, Tableau, Django, and the final AI analytics assistant.

The database is designed around the business entities identified during Phase 1:

* Customers
* Products
* Regions
* Employees
* Orders
* Order Items
* Payments

---

## 2. Database Name

The MySQL database will be named:

`business_analytics`

---

## 3. Database Design Approach

The project will use a normalized relational database design.

The main purpose of normalization is to keep different business entities separated, reduce unnecessary duplication, maintain data integrity, and make relationships between business entities clear.

The transactional model separates:

* Customer information
* Product information
* Geographic information
* Employee information
* Order information
* Order line-item information
* Payment information

---

## 4. Core Tables

The database will contain seven core tables:

1. `regions`
2. `customers`
3. `products`
4. `employees`
5. `orders`
6. `order_items`
7. `payments`

---

## 5. Entity Relationship Overview

```text
REGIONS
│
├──────────< CUSTOMERS
│
├──────────< EMPLOYEES
│
└──────────< ORDERS
                │
                ├──────────< ORDER_ITEMS >────────── PRODUCTS
                │
                └────────── PAYMENTS
```

### Relationships

| Parent    | Child       | Relationship |
| --------- | ----------- | ------------ |
| Regions   | Customers   | One-to-Many  |
| Regions   | Employees   | One-to-Many  |
| Regions   | Orders      | One-to-Many  |
| Customers | Orders      | One-to-Many  |
| Employees | Orders      | One-to-Many  |
| Orders    | Order Items | One-to-Many  |
| Products  | Order Items | One-to-Many  |
| Orders    | Payments    | One-to-One   |

---

## 6. Regions Table

### Purpose

Stores geographic regions used by the company.

| Column      | Data Type    | Key | Description              |
| ----------- | ------------ | --- | ------------------------ |
| region_id   | INT          | PK  | Unique region identifier |
| region_name | VARCHAR(50)  |     | Region name              |
| state       | VARCHAR(100) |     | State                    |
| zone        | VARCHAR(50)  |     | Business zone            |

Expected scale: approximately 20–30 regions.

---

## 7. Customers Table

### Purpose

Stores customer master information.

| Column            | Data Type    | Key | Description                |
| ----------------- | ------------ | --- | -------------------------- |
| customer_id       | INT          | PK  | Unique customer identifier |
| customer_name     | VARCHAR(150) |     | Customer name              |
| gender            | VARCHAR(20)  |     | Gender                     |
| date_of_birth     | DATE         |     | Customer date of birth     |
| city              | VARCHAR(100) |     | Customer city              |
| state             | VARCHAR(100) |     | Customer state             |
| region_id         | INT          | FK  | Customer's region          |
| registration_date | DATE         |     | Registration date          |
| customer_segment  | VARCHAR(50)  |     | Customer business segment  |

Expected scale: approximately 5,000 customers.

---

## 8. Products Table

### Purpose

Stores the company's product catalog.

| Column         | Data Type     | Key | Description               |
| -------------- | ------------- | --- | ------------------------- |
| product_id     | INT           | PK  | Unique product identifier |
| product_name   | VARCHAR(200)  |     | Product name              |
| category       | VARCHAR(100)  |     | Product category          |
| subcategory    | VARCHAR(100)  |     | Product subcategory       |
| supplier       | VARCHAR(150)  |     | Supplier                  |
| unit_cost      | DECIMAL(12,2) |     | Cost per unit             |
| selling_price  | DECIMAL(12,2) |     | Current selling price     |
| stock_quantity | INT           |     | Available stock quantity  |

Expected scale: approximately 500 products.

---

## 9. Employees Table

### Purpose

Stores employee and salesperson information.

| Column        | Data Type     | Key | Description                |
| ------------- | ------------- | --- | -------------------------- |
| employee_id   | INT           | PK  | Unique employee identifier |
| employee_name | VARCHAR(150)  |     | Employee name              |
| department    | VARCHAR(100)  |     | Department                 |
| designation   | VARCHAR(100)  |     | Job designation            |
| region_id     | INT           | FK  | Employee's region          |
| joining_date  | DATE          |     | Employee joining date      |
| salary        | DECIMAL(12,2) |     | Employee salary            |

Expected scale: approximately 50–100 employees.

---

## 10. Orders Table

### Purpose

Stores order-level transaction information.

| Column        | Data Type   | Key | Description                        |
| ------------- | ----------- | --- | ---------------------------------- |
| order_id      | INT         | PK  | Unique order identifier            |
| customer_id   | INT         | FK  | Customer who placed the order      |
| employee_id   | INT         | FK  | Employee associated with the order |
| order_date    | DATE        |     | Date order was placed              |
| region_id     | INT         | FK  | Region associated with order       |
| order_status  | VARCHAR(30) |     | Current order status               |
| shipping_date | DATE        |     | Date order was shipped             |
| delivery_date | DATE        |     | Date order was delivered           |

Expected scale: approximately 50,000 orders.

Possible order statuses:

* Completed
* Pending
* Cancelled
* Returned

---

## 11. Order Items Table

### Purpose

Stores individual products contained within each order.

An order can contain multiple products, so order-level information is separated from order-item-level information.

| Column           | Data Type     | Key | Description            |
| ---------------- | ------------- | --- | ---------------------- |
| order_item_id    | INT           | PK  | Unique order item      |
| order_id         | INT           | FK  | Related order          |
| product_id       | INT           | FK  | Product purchased      |
| quantity         | INT           |     | Quantity purchased     |
| unit_price       | DECIMAL(12,2) |     | Transaction unit price |
| discount_percent | DECIMAL(5,2)  |     | Discount percentage    |

Expected scale: 100,000+ order items.

---

## 12. Payments Table

### Purpose

Stores payment information associated with orders.

| Column         | Data Type     | Key        | Description               |
| -------------- | ------------- | ---------- | ------------------------- |
| payment_id     | INT           | PK         | Unique payment identifier |
| order_id       | INT           | FK, UNIQUE | Related order             |
| payment_date   | DATE          |            | Payment date              |
| payment_method | VARCHAR(50)   |            | Payment method            |
| payment_status | VARCHAR(30)   |            | Payment status            |
| amount         | DECIMAL(12,2) |            | Payment amount            |

Possible payment methods:

* Credit Card
* Debit Card
* UPI
* Net Banking
* Cash on Delivery
* Wallet

---

## 13. Primary Key Design

Each table has a primary key that uniquely identifies each record.

```text
regions      → region_id
customers    → customer_id
products     → product_id
employees    → employee_id
orders       → order_id
order_items  → order_item_id
payments     → payment_id
```

---

## 14. Foreign Key Design

The relationships are implemented through foreign keys.

```text
customers.region_id
    → regions.region_id

employees.region_id
    → regions.region_id

orders.customer_id
    → customers.customer_id

orders.employee_id
    → employees.employee_id

orders.region_id
    → regions.region_id

order_items.order_id
    → orders.order_id

order_items.product_id
    → products.product_id

payments.order_id
    → orders.order_id
```

---

## 15. Important Design Decision — Payments

The original project specification lists `payment_id` in the Orders table and `order_id` in the Payments table.

For this implementation, the payment relationship will be implemented using:

```text
payments.order_id → orders.order_id
```

and `payments.order_id` will be unique.

This creates a clean one-to-one relationship between an order and its payment without creating a circular foreign-key dependency.

If the business requirements later change to support multiple payment attempts for one order, this constraint can be changed to support a one-to-many relationship.

---

## 16. Transactional vs Analytical Fields

The core database will primarily store source/transactional attributes.

Examples:

* Quantity
* Unit Price
* Discount Percentage
* Unit Cost
* Order Date
* Customer
* Product
* Region

Derived analytical metrics will be calculated from these fields.

### Revenue

```text
Revenue = Quantity × Unit Price
```

### Discount Amount

```text
Discount Amount = Revenue × Discount Percentage / 100
```

### Net Sales

```text
Net Sales = Revenue − Discount Amount
```

### Cost

```text
Cost = Quantity × Unit Cost
```

### Profit

```text
Profit = Net Sales − Cost
```

### Profit Margin

```text
Profit Margin = Profit / Net Sales × 100
```

These derived metrics will be used later during Python analysis, SQL analysis, Power BI, Tableau, and Django analytics.

---

## 17. Data Integrity Rules

The database will eventually enforce appropriate integrity rules such as:

* Primary keys must be unique.
* Foreign-key values should reference valid parent records.
* Quantity should not be negative in cleaned data.
* Prices should not be negative.
* Discount percentage should be between 0 and 100.
* Shipping date should not occur before order date.
* Delivery date should not occur before order date.
* Payment amount should be valid for the associated transaction.

Some invalid values will intentionally be introduced during synthetic data generation so that the data-cleaning phase can demonstrate how these problems are detected and handled.

---

## 18. Expected Data Volume

| Table       | Expected Records |
| ----------- | ---------------: |
| Regions     |            20–30 |
| Customers   |           ~5,000 |
| Products    |             ~500 |
| Employees   |           50–100 |
| Orders      |          ~50,000 |
| Order Items |         100,000+ |
| Payments    |          ~50,000 |

These volumes are planning targets rather than strict requirements during development.

---

## 19. Why This Data Model Is Suitable

The model separates different business entities while preserving their relationships.

For example:

```text
Customer
    ↓
Order
    ↓
Order Item
    ↓
Product
```

This allows the project to analyze:

* Customer behavior
* Product performance
* Sales performance
* Regional performance
* Employee performance
* Payment behavior
* Profitability
* Customer segmentation

The model also provides a suitable foundation for SQL joins, aggregation, BI dashboards, and later analytical applications.


