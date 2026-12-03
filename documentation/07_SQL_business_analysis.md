# Phase 7 — MySQL / SQL Business Analysis

## 7.1 Objective

The objective of the SQL analysis phase is to use the normalized MySQL database to answer important business questions related to sales, customers, products, regions, employees, payments, discounts, and order operations.

The database contains seven related tables:

* `regions`
* `customers`
* `products`
* `employees`
* `orders`
* `order_items`
* `payments`

The SQL analysis layer converts the normalized transactional data into business-level insights.

---

## 7.2 Database Used

Database:

```text
business_analytics
```

Tables:

```text
regions
customers
products
employees
orders
order_items
payments
```

### Final row counts

| Table       |   Rows |
| ----------- | -----: |
| Regions     |     10 |
| Customers   |  5,000 |
| Products    |    500 |
| Employees   |    100 |
| Orders      | 20,000 |
| Order Items | 49,963 |
| Payments    | 20,000 |

---

## 7.3 Relationship Validation

The following relationships were validated:

```text
Regions → Customers
Regions → Employees
Regions → Orders

Customers → Orders
Employees → Orders

Orders → Order Items
Products → Order Items

Orders → Payments
```

All relationship validation queries returned zero invalid/orphan records.

Therefore, the database relationships were successfully validated before business analysis.

---

# 7.4 Business Queries

## Query 1 — Overall Business Performance

### Purpose

Measure the overall business performance using orders, quantities, revenue, discounts, net sales, cost, profit, and profit margin.

### Key result

```text
Total Orders        = 20,000
Total Order Items   = 49,963
Total Quantity      = 150,148
Total Revenue       = ₹103,762,798.70
Total Discount      = ₹5,977,453.49
Total Net Sales     ≈ ₹97.79M
Total Cost          = ₹75,605,175.12
Total Profit        = ₹22,180,170.09
Profit Margin       = 22.68%
```

### Business interpretation

The business generated approximately ₹97.79M in net sales and ₹22.18M in profit, producing an overall profit margin of approximately 22.68%.

---

# Query 2 — Yearly Sales Performance

### Purpose

Compare sales and profitability across years.

| Year | Orders | Net Sales | Profit | Margin |
| ---- | -----: | --------: | -----: | -----: |
| 2023 |  3,216 |   ₹15.58M | ₹3.52M | 22.60% |
| 2024 |  4,402 |   ₹21.66M | ₹4.90M | 22.65% |
| 2025 |  6,761 |   ₹33.12M | ₹7.54M | 22.76% |
| 2026 |  5,621 |   ₹27.42M | ₹6.22M | 22.67% |

### Business interpretation

Sales increased substantially from 2023 through 2025.

2026 is a partial year in the dataset, so it should not be directly compared with the full-year 2025 result.

---

# Query 3 — Monthly Sales Performance

### Purpose

Identify monthly sales patterns and seasonal movement.

The query calculates monthly net sales using:

```text
Net Sales =
Quantity × Unit Price × (1 − Discount % / 100)
```

### Important observations

2023 monthly sales ranged approximately from ₹1.08M to ₹1.53M.

2024 showed a higher monthly sales level, reaching approximately ₹2.23M in December.

2025 showed further growth, reaching approximately ₹3.40M in December.

2026 monthly sales remained above ₹3M throughout the available January–August period.

### Business interpretation

The monthly trend demonstrates strong growth in the simulated business over time, while also showing month-to-month fluctuations.

---

# Query 4 — Category Performance

### Purpose

Compare product categories based on orders, quantity, net sales, cost, profit, and margin.

| Category        | Net Sales | Profit | Margin |
| --------------- | --------: | -----: | -----: |
| Home Appliances |   ₹20.83M | ₹4.77M | 22.89% |
| Sports          |   ₹20.79M | ₹5.06M | 24.33% |
| Furniture       |   ₹20.43M | ₹4.26M | 20.87% |
| Electronics     |   ₹18.74M | ₹4.26M | 22.73% |
| Fashion         |   ₹16.99M | ₹3.83M | 22.53% |

### Business interpretation

Sports has the highest profit among the major categories and also has the highest profit margin at 24.33%.

Furniture has the lowest category margin at 20.87%, suggesting comparatively lower profitability despite strong sales volume.

---

# Query 5 — Subcategory Performance

### Purpose

Identify the strongest and weakest subcategories.

### Important results

Top-performing subcategories by net sales included:

* Sports Fitness — approximately ₹8.08M
* Sports Outdoor — approximately ₹6.51M
* Furniture Storage — approximately ₹6.43M
* Home Appliances Cleaning — approximately ₹6.27M
* Sports Equipment — approximately ₹6.21M

Sports Equipment achieved a particularly strong margin of approximately 26.44%.

### Business interpretation

Subcategory-level analysis provides more actionable information than category-level analysis because management can identify specific product groups that drive sales or margins.

---

# Query 6 — Top Products by Net Sales

### Purpose

Identify individual products generating the highest net sales.

### Top product

```text
Product 353
Personal Care 353
Category: Home Appliances

Net Sales ≈ ₹516,563
Profit ≈ ₹167,359
```

Other strong products included Product 66, Product 167, Product 35, and Product 321.

### Business interpretation

A relatively small group of products contributes significant sales and should be monitored for inventory availability, pricing, and promotions.

---

# Query 7 — Top Products by Profit

### Purpose

Identify products that contribute the highest absolute profit.

### Top product

```text
Product 353
Profit ≈ ₹167,359
Profit Margin ≈ 32.40%
```

Other high-profit products included Product 66, Product 109, Product 321, and Product 35.

### Business interpretation

A product with high sales is not necessarily the most profitable product. Therefore, both net sales and profit rankings should be considered when making product decisions.

---

# Query 8 — Discount Performance

### Purpose

Understand how discount levels relate to sales and profitability.

| Discount | Net Sales |  Profit | Margin |
| -------- | --------: | ------: | -----: |
| 0%       |   ₹41.60M | ₹11.29M | 27.14% |
| 5%       |   ₹24.30M |  ₹5.62M | 23.13% |
| 10%      |   ₹18.94M |  ₹3.62M | 19.09% |
| 15%      |    ₹8.70M |  ₹1.27M | 14.58% |
| 20%      |    ₹4.23M |  ₹0.38M |  8.99% |

### Business interpretation

Higher discounts are associated with lower profit margins in the dataset.

This supports a business recommendation to use deeper discounts selectively rather than applying them broadly.

This is an association, not proof that discounts directly cause lower profitability.

---

# Query 9 — Top Customers by Net Sales

### Purpose

Identify high-value customers based on total net sales.

### Top customers included

```text
Hemani Banik      ≈ ₹73,797
Dominic Tandon    ≈ ₹72,927
Nihal Patel       ≈ ₹70,763
Simon Borah       ≈ ₹69,750
Tara Dixit        ≈ ₹67,680
```

### Business interpretation

High-value customers can be prioritized for retention programs, personalized offers, and relationship management.

---

# Query 10 — Top Customers by Profit

### Purpose

Identify customers generating the greatest absolute profit.

The analysis considers both customer sales and associated product costs.

### Business interpretation

Customer profitability is more useful than revenue alone because a high-revenue customer may not necessarily be equally profitable.

---

# Query 11 — Customer Type Performance

### Purpose

Compare New, Repeat, and No Purchase customers.

| Customer Type | Customers | Orders | Net Sales |  Profit |
| ------------- | --------: | -----: | --------: | ------: |
| Repeat        |     4,553 | 19,634 |   ₹96.05M | ₹21.78M |
| New           |       366 |    366 |    ₹1.74M |  ₹0.40M |
| No Purchase   |        81 |      0 |        ₹0 |      ₹0 |

### Business interpretation

Repeat customers dominate the business in the generated dataset.

Approximately 91.06% of customers are repeat customers, while 1.62% have not yet made a purchase.

This suggests customer retention is an important business strength and the 81 no-purchase customers represent a potential conversion opportunity.

---

# Query 12 — Historical Customer Value

### Purpose

Identify customers with the strongest historical contribution to the business.

The query ranks customers using accumulated transaction performance.

### Business interpretation

Historical customer value helps identify customers who may deserve stronger retention attention.

This analysis complements the customer-type analysis because two customers with the same current customer type can have very different historical values.

---

# Query 13 — Regional Performance

### Purpose

Compare regions based on orders, quantity, net sales, cost, profit, and profit margin.

| Region       | Net Sales | Profit | Margin |
| ------------ | --------: | -----: | -----: |
| Ahmedabad    |   ₹10.66M | ₹2.40M | 22.47% |
| Bengaluru    |   ₹10.46M | ₹2.36M | 22.54% |
| Lucknow      |   ₹10.27M | ₹2.33M | 22.66% |
| Mumbai Metro |   ₹10.00M | ₹2.26M | 22.56% |
| Hyderabad    |    ₹9.77M | ₹2.22M | 22.74% |
| Jaipur       |    ₹9.67M | ₹2.22M | 22.92% |
| Delhi NCR    |    ₹9.37M | ₹2.13M | 22.76% |
| Kolkata      |    ₹9.35M | ₹2.11M | 22.54% |
| Pune         |    ₹9.17M | ₹2.10M | 22.94% |
| Chennai      |    ₹9.04M | ₹2.06M | 22.76% |

### Business interpretation

Ahmedabad is the highest-sales region, while Pune has a slightly higher margin than Ahmedabad.

This demonstrates why regional analysis should consider both sales volume and profitability.

---

# Query 14 — Employee Performance

### Purpose

Evaluate employee-level sales and profitability performance.

### Top employee by net sales

```text
Anjali Thaman
Net Sales ≈ ₹1.18M
Profit ≈ ₹250,811
Margin = 21.28%
```

Other high-performing employees included Devika Dhar, Ucchal Kanda, Tanay Barad, and Waida Saraf.

### Business interpretation

Employee performance analysis can support sales management, performance reviews, training, incentive planning, and resource allocation.

---

# Query 15 — Payment Method Performance

| Payment Method   | Transactions |  Share |
| ---------------- | -----------: | -----: |
| UPI              |        3,429 | 17.15% |
| Wallet           |        3,383 | 16.92% |
| Credit Card      |        3,331 | 16.66% |
| Cash on Delivery |        3,316 | 16.58% |
| Debit Card       |        3,276 | 16.38% |
| Net Banking      |        3,265 | 16.33% |

### Business interpretation

UPI is the most frequently used payment method, although payment methods are relatively evenly distributed.

This suggests that the business should continue supporting multiple payment channels rather than depending heavily on one method.

---

# Query 16 — Payment Status Analysis

| Payment Status | Transactions | Transaction Share |
| -------------- | -----------: | ----------------: |
| Successful     |       16,105 |            80.53% |
| Refunded       |        1,493 |             7.47% |
| Failed         |        1,391 |             6.96% |
| Pending        |        1,011 |             5.06% |

### Business interpretation

Approximately 80.53% of payment transactions are successful.

Failed, pending, and refunded transactions represent operational areas that can be investigated to improve payment conversion and customer experience.

---

# Query 17 — Order Status Analysis

| Order Status | Orders |  Share |
| ------------ | -----: | -----: |
| Completed    | 14,134 | 70.67% |
| Shipped      |  1,971 |  9.86% |
| Pending      |  1,911 |  9.56% |
| Returned     |  1,013 |  5.07% |
| Cancelled    |    971 |  4.86% |

### Business interpretation

The majority of orders are completed.

However, pending, returned, and cancelled orders provide opportunities for operational improvement.

---

# Query 18 — Customer Geographic Performance

### Purpose

Analyze customer contribution at the state level.

### Highest net-sales states

```text
Goa             ≈ ₹4.09M
Telangana       ≈ ₹4.08M
West Bengal     ≈ ₹3.85M
Odisha          ≈ ₹3.83M
Madhya Pradesh  ≈ ₹3.80M
```

### Highest margin observed

```text
Chhattisgarh — 23.32%
```

### Business interpretation

State-level analysis provides a more granular geographic view than the operational region analysis.

It can help identify markets with high sales potential and markets with stronger profitability.

---

# Query 19 — Average Order Value by Customer Type

| Customer Type | Customers | Orders | Net Sales |       AOV |
| ------------- | --------: | -----: | --------: | --------: |
| Repeat        |     4,553 | 19,634 |   ₹96.05M | ₹4,891.80 |
| New           |       366 |    366 |    ₹1.74M | ₹4,753.61 |
| No Purchase   |        81 |      0 |        ₹0 |       N/A |

### Business interpretation

Repeat customers have a slightly higher average order value than new customers.

This supports the importance of customer retention and repeat purchasing behavior.

---

# Query 20 — Monthly Sales Growth

### Purpose

Calculate month-over-month changes in net sales.

The query uses the SQL window function:

```sql
LAG()
```

to compare each month with the previous month.

### Examples of monthly movement

```text
Apr-2023  +27.43%
Aug-2023  +30.20%
Mar-2024  +25.89%
Dec-2024  +12.02%
Mar-2025   +8.39%
Jun-2025  +12.26%
Oct-2025   +9.95%
Jan-2026   +4.34%
Jul-2026   +8.38%
Aug-2026  -10.69%
```

### Business interpretation

Monthly sales show considerable short-term fluctuations despite the broader upward trend.

The latest available month, August 2026, declined 10.69% from July 2026. This should be investigated through product, regional, discount, and customer-level analysis rather than interpreted as an annual decline.

---

# 7.5 SQL Techniques Demonstrated

The 20 queries demonstrate the following SQL capabilities:

### Aggregation

```sql
SUM()
COUNT()
AVG()
```

Used for business metrics such as sales, profit, quantity, transactions, and average order value.

### Grouping

```sql
GROUP BY
```

Used for:

* years
* months
* categories
* subcategories
* products
* customers
* regions
* employees
* payment methods
* payment statuses
* order statuses

### Joins

```sql
INNER JOIN
LEFT JOIN
```

Used to combine normalized transactional tables.

### Conditional logic

```sql
CASE
    WHEN ...
    THEN ...
END
```

Used for customer classification.

### Window functions

```sql
LAG()
```

Used to calculate month-over-month sales growth.

### Date functions

```sql
YEAR()
MONTH()
DATE_FORMAT()
```

Used for time-based analysis.

### NULL handling

```sql
NULLIF()
```

Used to prevent division-by-zero problems.

### Subqueries

Subqueries were used to calculate percentage shares against overall totals.

---

# 7.6 SQL Validation Summary

All 20 required business queries were executed successfully.

| Validation Area            | Status |
| -------------------------- | ------ |
| Database exists            | ✅      |
| Seven tables available     | ✅      |
| Primary-key integrity      | ✅      |
| Foreign-key relationships  | ✅      |
| Orphan relationship checks | ✅      |
| Row counts validated       | ✅      |
| Query 1                    | ✅      |
| Query 2                    | ✅      |
| Query 3                    | ✅      |
| Query 4                    | ✅      |
| Query 5                    | ✅      |
| Query 6                    | ✅      |
| Query 7                    | ✅      |
| Query 8                    | ✅      |
| Query 9                    | ✅      |
| Query 10                   | ✅      |
| Query 11                   | ✅      |
| Query 12                   | ✅      |
| Query 13                   | ✅      |
| Query 14                   | ✅      |
| Query 15                   | ✅      |
| Query 16                   | ✅      |
| Query 17                   | ✅      |
| Query 18                   | ✅      |
| Query 19                   | ✅      |
| Query 20                   | ✅      |

## Final SQL Phase Status

```text
PHASE 7 — MYSQL / SQL BUSINESS ANALYSIS

Database Design        : PASSED
Data Loading           : PASSED
Relationship Validation : PASSED
Business Queries       : 20 / 20 PASSED
SQL Validation         : PASSED
Documentation          : COMPLETED
```

---

# 7.7 Explanation

### Question: Why did you use MySQL after Python?

**Answer:**

> Python and Pandas were used for data generation, cleaning, feature engineering, exploratory analysis, and statistical analysis. MySQL was then used to store the business data in a normalized relational structure and perform reusable business queries. This allowed me to demonstrate both Python-based analytics and SQL-based business intelligence.

### Question: Why did you normalize the database?

**Answer:**

> The data was separated into entities such as customers, products, orders, employees, regions, order items, and payments. This reduces unnecessary duplication and maintains referential integrity through primary and foreign keys.

### Question: How did you calculate profit?

**Answer:**

> Net sales were calculated as quantity multiplied by unit price after applying the discount. Product cost was calculated using quantity multiplied by unit cost. Profit was then calculated as net sales minus cost.

### Question: Why did you use `LAG()`?

**Answer:**

> I used the SQL `LAG()` window function in the monthly growth analysis so that each month's sales could be compared with the previous month's sales without requiring a self-join.

### Question: What was your most important SQL finding?

**Answer:**

> One important finding was that repeat customers generated approximately ₹96.05M of net sales compared with approximately ₹1.74M from new customers. Another important finding was that higher discount levels were associated with substantially lower profit margins.

### Question: Does your SQL analysis prove that discounts cause lower profits?

**Answer:**

> No. The analysis shows an association between discount level and profitability. It does not establish causality. Other factors could influence the relationship, so I would describe the result as an observed association rather than a causal conclusion.

---

# 7.8 Business Value

The SQL layer transforms the normalized transactional database into decision-support information.

The analysis can support:

* sales performance monitoring
* product portfolio decisions
* customer retention
* regional planning
* employee performance analysis
* discount strategy
* payment optimization
* order operations
* monthly sales monitoring

The resulting SQL outputs will also provide source metrics for the later Excel, Power BI, Tableau, Django, and AI layers.
