# Phase 3 — Synthetic Data Generation

## 1. Overview

The objective of Phase 3 is to generate a realistic synthetic dataset for the AI-Powered Business Intelligence and Customer Analytics Platform.

The database schema was designed and implemented during Phase 2. The database contains seven relational tables:

* regions
* customers
* products
* employees
* orders
* order_items
* payments

In this phase, Python will be used to generate synthetic business data that follows the relationships and constraints defined in the MySQL database schema.

The generated dataset will later be used for:

* Exploratory Data Analysis using Python
* SQL-based business analysis
* Customer analytics
* Sales and profitability analysis
* Excel reporting
* Power BI dashboards
* Tableau dashboards
* AI-powered analytics
* Django web application development

---

## 2. Dataset Generation Approach

The synthetic dataset will be generated using Python.

The main objective is not simply to create random records. The generated data should represent a realistic business environment with logical relationships between customers, products, employees, orders, order items, and payments.

The data generation process follows the same dependency order as the relational database:

```text
regions
   ↓
customers
employees
   ↓
products
   ↓
orders
   ↓
order_items
payments
```

Parent tables must be generated before child tables so that foreign key relationships remain valid.

---

## 3. Planned Dataset Size

The following dataset size will be used:

| Table       | Planned Records |
| ----------- | --------------: |
| Regions     |              10 |
| Customers   |           5,000 |
| Products    |             500 |
| Employees   |             100 |
| Orders      |          20,000 |
| Order Items |        Variable |
| Payments    |          20,000 |

The order_items table will contain multiple products for many orders. Therefore, the final number of order item records is expected to be larger than the number of orders.

---

## 4. Data Relationships

The generated data follows the relational structure below:

```text
regions
   │
   ├── customers
   │
   ├── employees
   │
   └── orders
          │
          ├── order_items
          │        │
          │        └── products
          │
          └── payments
```

The foreign key relationships are:

* customers.region_id → regions.region_id
* employees.region_id → regions.region_id
* orders.customer_id → customers.customer_id
* orders.employee_id → employees.employee_id
* orders.region_id → regions.region_id
* order_items.order_id → orders.order_id
* order_items.product_id → products.product_id
* payments.order_id → orders.order_id

---

## 5. Synthetic Data Design Principles

The generated data will follow these principles:

### Referential Integrity

All foreign key values will reference valid records in their parent tables.

### Realistic Dates

Customer registration dates, employee joining dates, order dates, shipping dates, delivery dates, and payment dates will follow logical date relationships.

For example:

```text
registration_date < order_date

joining_date < order_date

shipping_date >= order_date

delivery_date >= shipping_date
```

### Realistic Product Pricing

Each product will contain:

* Unit cost
* Selling price
* Stock quantity

The selling price will generally be higher than the unit cost to support profitability analysis.

### Realistic Orders

Orders will contain different statuses, including:

* Completed
* Pending
* Cancelled
* Shipped
* Returned

Completed and shipped orders may contain shipping and delivery information depending on their status.

### Multiple Products Per Order

Each order may contain one or more products. This creates a realistic one-to-many relationship between orders and order_items.

### Payment Relationships

Each order will have one associated payment record, following the one-to-one relationship implemented in the database.

---

## 6. Generated Files

The Python data generation process will create the following CSV files:

```text
data/raw/
├── regions.csv
├── customers.csv
├── products.csv
├── employees.csv
├── orders.csv
├── order_items.csv
└── payments.csv
```

These files will represent the initial generated dataset.

---

## 7. Data Validation

After generating the dataset, the following checks will be performed:

* Verify row counts for each table
* Verify primary key uniqueness
* Verify foreign key relationships
* Check for missing values
* Validate numeric values
* Validate discount percentages
* Validate product pricing
* Validate date relationships
* Verify one payment per order

---

## 8. Expected Outcome

At the end of Phase 3, the project will contain a complete synthetic business dataset that is ready for:

1. Data validation
2. Data cleaning
3. Exploratory Data Analysis
4. MySQL data loading
5. Business analytics
6. Dashboard development

The generated dataset will form the foundation for all later phases of the project.


# Phase 3B — Raw Data Inspection, Quality Validation and MySQL Loading

## 1. Objective

The objective of Phase 3B is to inspect the synthetic CSV datasets generated in Phase 3A, verify their structural and business quality, and prepare the validated datasets for loading into the existing MySQL database.

This phase acts as a quality gate between synthetic data generation and database ingestion.

---

## 2. Source Dataset

The datasets were generated using Python, Pandas, NumPy, Faker, and controlled randomization.

The generated files are stored in:

```text
data/raw/
```

The seven source files are:

```text
regions.csv
customers.csv
products.csv
employees.csv
orders.csv
order_items.csv
payments.csv
```

---

## 3. Generated Dataset Size

| Dataset     |            Expected Records |
| ----------- | --------------------------: |
| Regions     |                          10 |
| Customers   |                       5,000 |
| Products    |                         500 |
| Employees   |                         100 |
| Orders      |                      20,000 |
| Order Items | Approximately 20,000–80,000 |
| Payments    |                      20,000 |

The actual Phase 3A result contains 49,866 order-item records.

---

## 4. Inspection Objectives

The raw CSV datasets are inspected for:

* File existence
* Row counts
* Column names
* Data types
* Missing values
* Duplicate rows
* Numeric-column summaries
* Positive quantities
* Valid discount percentages
* Valid product pricing
* Non-negative payment amounts
* Valid shipping-date relationships
* Valid delivery-date relationships

---

## 5. Quality Validation

The inspection process confirms that the exported files can be examined independently from the original generation process.

This provides a second validation layer before database ingestion.

The validation results will be recorded after executing:

```text
scripts/inspect_raw_data.py
```

---

## 6. Database Loading Strategy

After raw CSV inspection is successfully completed, the datasets will be loaded into the existing MySQL database:

```text
business_analytics
```

The loading order will follow the foreign-key dependency structure.

### Loading order

1. Regions
2. Customers
3. Products
4. Employees
5. Orders
6. Order Items
7. Payments

This order ensures that referenced parent records exist before dependent records are inserted.

---

## 7. Foreign-Key Dependency Logic

The database relationships are:

```text
Regions
   ├── Customers
   ├── Employees
   └── Orders

Customers
   └── Orders

Employees
   └── Orders

Orders
   ├── Order Items
   └── Payments

Products
   └── Order Items
```

Therefore, parent tables must be loaded before child tables.

---

## 8. Database Validation After Loading

After CSV ingestion, MySQL validation will compare database record counts against the source CSV files.

The following checks will be performed:

* Table row counts
* Primary-key uniqueness
* Foreign-key consistency
* One payment per order
* Order-item relationships
* Product relationships
* Customer relationships
* Employee relationships
* Region relationships

---

## 9. Expected Outcome

At the end of Phase 3B:

* All seven CSV files have been inspected.
* Dataset structures have been verified.
* Data-quality checks have been performed.
* The validated datasets are loaded into MySQL.
* MySQL row counts match the source CSV files.
* Foreign-key relationships remain valid.
* The database is ready for Python-based analysis and data-cleaning workflows.


