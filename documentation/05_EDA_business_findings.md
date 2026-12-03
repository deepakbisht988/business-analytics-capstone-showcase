# 05 — EDA Business Findings

## 1. EDA Objective

The objective of Exploratory Data Analysis (EDA) is to understand the business dataset from multiple dimensions before performing statistical analysis.

The analysis focuses on:

* Overall business performance
* Customer behavior
* Time-based sales trends
* Product and category performance
* Discount and profitability relationships
* Regional performance
* Employee performance
* Payment behavior
* Order and fulfillment performance

EDA is descriptive in nature. The findings in this document describe observed patterns in the dataset and do not establish causal relationships.

---

# 2. Dataset Scope

The EDA was performed using the cleaned and feature-engineered datasets.

| Dataset     | Records |
| ----------- | ------: |
| Regions     |      10 |
| Customers   |   5,000 |
| Products    |     500 |
| Employees   |     100 |
| Orders      |  20,000 |
| Order Items |  49,963 |
| Payments    |  20,000 |

The main financial metrics used in the analysis are:

* Revenue
* Discount Amount
* Net Sales
* Cost
* Profit
* Profit Margin

### Financial Definitions

**Revenue**

Revenue represents the gross sales value before discount.

`Revenue = Quantity × Unit Price`

**Discount Amount**

`Discount Amount = Revenue × Discount % / 100`

**Net Sales**

`Net Sales = Revenue − Discount Amount`

**Cost**

`Cost = Quantity × Unit Cost`

**Profit**

`Profit = Net Sales − Cost`

**Profit Margin**

`Profit Margin = Profit / Net Sales × 100`

---

# 3. Overall Business Performance

The complete dataset contains approximately ₹103.76 million in gross revenue.

After discounts, total net sales are approximately ₹97.79 million.

Total cost is approximately ₹75.61 million and total profit is approximately ₹22.18 million.

| Metric                      |     Value |
| --------------------------- | --------: |
| Total Revenue               |  ₹103.76M |
| Total Discount              |    ₹5.98M |
| Total Net Sales             |   ₹97.79M |
| Total Cost                  |   ₹75.61M |
| Total Profit                |   ₹22.18M |
| Overall Profit Margin       |    22.68% |
| Total Orders                |    20,000 |
| Total Order Items           |    49,963 |
| Total Customers             |     5,000 |
| Overall Average Order Value | ₹4,889.27 |

The financial calculations were validated in the EDA notebook. Revenue, Net Sales, and Profit calculations all passed validation.

---

# 4. Customer Behavior Findings

## 4.1 Customer Type Distribution

After correcting the customer classification, the customer base consists of:

| Customer Type | Customers | Percentage |
| ------------- | --------: | ---------: |
| Repeat        |     4,553 |     91.06% |
| New           |       366 |      7.32% |
| No Purchase   |        81 |      1.62% |
| **Total**     | **5,000** |   **100%** |

Repeat customers represent the largest customer group.

The correction separates customers with zero orders from customers who have actually made their first purchase. This prevents customers with no purchase history from being incorrectly classified as new customers.

## 4.2 Customer Revenue Contribution

Repeat customers generated approximately:

**₹101.92 million in revenue**

New customers generated approximately:

**₹1.84 million in revenue**

Therefore, the majority of observed revenue is associated with repeat customers.

## 4.3 Customer Profit Contribution

Repeat customers generated approximately:

**₹21.78 million in profit**

New customers generated approximately:

**₹0.40 million in profit**

This shows that repeat customers account for the majority of observed profitability.

## 4.4 Customer Age Distribution

The average customer age is approximately **46.87 years**.

The customer distribution across age buckets is:

| Age Bucket | Customers |
| ---------- | --------: |
| 18–25      |       576 |
| 26–35      |       862 |
| 36–45      |       858 |
| 46–55      |       898 |
| 56–65      |       843 |
| 65+        |       900 |
| Under 18   |        63 |

The dataset therefore contains customers across a broad range of ages.

## 4.5 Customer-Level Observations

The average number of orders per customer is approximately 4.

Customer total orders range from 0 to 11.

The average customer revenue is approximately ₹20,753, while the maximum observed customer revenue is approximately ₹79,779.

The average customer profit is approximately ₹4,436, with the maximum observed customer profit approximately ₹19,311.

### Business Interpretation

The customer analysis shows that repeat customers represent the dominant customer group and contribute the majority of observed revenue and profit.

The corrected classification also identifies 81 customers with no purchase history, which should be treated separately from actual new customers in subsequent business analysis.

---

# 5. Time-Based Sales Trend Findings

## 5.1 Yearly Performance

Yearly business performance is summarized below:

| Year | Net Sales | Profit | Profit Margin |
| ---- | --------: | -----: | ------------: |
| 2023 |   ₹15.58M | ₹3.52M |        22.60% |
| 2024 |   ₹21.66M | ₹4.90M |        22.65% |
| 2025 |   ₹33.12M | ₹7.54M |        22.76% |
| 2026 |   ₹27.42M | ₹6.22M |        22.67% |

## 5.2 Year-over-Year Growth

Net sales growth:

* 2023 → 2024: **38.96%**
* 2024 → 2025: **52.95%**
* 2025 → 2026: **-17.21%**

Profit growth:

* 2023 → 2024: **39.26%**
* 2024 → 2025: **53.71%**
* 2025 → 2026: **-17.55%**

However, the 2026 dataset represents a partial year.

Therefore, the calculated negative 2026 growth rate should not be interpreted as a full-year decline because 2025 represents a complete year while 2026 is incomplete.

A valid year-over-year comparison for 2026 should compare the same months in 2025 and 2026.

## 5.3 Monthly Performance

The highest observed month in the dataset is:

**July 2026**

* Net Sales: ₹3,641,948.49
* Profit: ₹837,759.18

The lowest net-sales month is:

**March 2023**

* Net Sales: ₹1,078,816.55
* Profit: ₹250,250.55

The lowest-profit month is:

**February 2023**

* Net Sales: ₹1,107,493.73
* Profit: ₹249,887.45

### Business Interpretation

The time-series analysis shows substantial growth in net sales and profit from 2023 through 2025.

Monthly performance varies throughout the analyzed period.

The 2026 values must be treated as partial-year observations rather than complete annual performance.

---

# 6. Product and Category Performance Findings

## 6.1 Category Performance

Category-level results are:

| Category        | Net Sales | Profit | Profit Margin |
| --------------- | --------: | -----: | ------------: |
| Home Appliances |   ₹20.83M | ₹4.77M |        22.89% |
| Sports          |   ₹20.79M | ₹5.06M |        24.33% |
| Furniture       |   ₹20.43M | ₹4.26M |        20.87% |
| Electronics     |   ₹18.74M | ₹4.26M |        22.73% |
| Fashion         |   ₹16.99M | ₹3.83M |        22.53% |

Home Appliances generated the highest net sales at approximately **₹20.83 million**.

Sports generated approximately **₹5.06 million in profit** and recorded the highest observed category profit margin of **24.33%**.

Furniture recorded the lowest category profit margin at **20.87%**.

## 6.2 Category Quantity

Quantity sold by category:

| Category        | Quantity |
| --------------- | -------: |
| Furniture       |   32,441 |
| Sports          |   31,789 |
| Electronics     |   29,075 |
| Fashion         |   28,815 |
| Home Appliances |   28,028 |

Furniture recorded the highest quantity sold, while Home Appliances generated the highest net sales.

This demonstrates that sales volume and monetary sales do not necessarily produce the same category ordering.

## 6.3 Top Products

The top product by net sales in the analysis is:

**Product 353 — Personal Care 353**

* Category: Home Appliances
* Net Sales: ₹516,562.86
* Profit: ₹167,358.69
* Quantity: 367
* Order Items: 124

Other high-performing products include products from Home Appliances, Sports, and Furniture.

### Business Interpretation

Product and category analysis demonstrates the importance of evaluating multiple metrics.

Net sales identify revenue contribution, while profit and profit margin provide additional information about profitability.

A category or product with high sales volume does not necessarily have the highest profit margin.

---

# 7. Discount and Profitability Findings

## 7.1 Discount Distribution

The dataset contains five discount levels:

| Discount | Order Items |
| -------: | ----------: |
|       0% |      20,082 |
|       5% |      12,360 |
|      10% |      10,029 |
|      15% |       4,958 |
|      20% |       2,534 |

The largest number of order items has no discount.

## 7.2 Profit Margin by Discount

| Discount | Net Sales |  Profit | Profit Margin |
| -------: | --------: | ------: | ------------: |
|       0% |   ₹41.60M | ₹11.29M |        27.14% |
|       5% |   ₹24.30M |  ₹5.62M |        23.13% |
|      10% |   ₹18.94M |  ₹3.62M |        19.09% |
|      15% |    ₹8.70M |  ₹1.27M |        14.58% |
|      20% |    ₹4.23M |  ₹0.38M |         8.99% |

The observed profit margin decreases progressively as the discount percentage increases.

Profit margin changes from:

**27.14% at 0% discount**

to:

**8.99% at 20% discount**

This represents a difference of approximately **18.15 percentage points**.

### Business Interpretation

The EDA shows a strong descriptive association between higher discount levels and lower observed profit margins.

However, this analysis does not establish that higher discounts caused the lower margins.

Other factors could also contribute to profitability differences.

Statistical analysis will therefore be used in the next phase to investigate relationships more formally.

---

# 8. Regional Performance Findings

Regional performance is summarized below:

| Region       | Net Sales | Profit | Profit Margin |
| ------------ | --------: | -----: | ------------: |
| Ahmedabad    |   ₹10.66M | ₹2.40M |        22.47% |
| Bengaluru    |   ₹10.46M | ₹2.36M |        22.54% |
| Lucknow      |   ₹10.27M | ₹2.33M |        22.66% |
| Mumbai Metro |   ₹10.00M | ₹2.26M |        22.56% |
| Hyderabad    |    ₹9.77M | ₹2.22M |        22.74% |
| Jaipur       |    ₹9.67M | ₹2.22M |        22.92% |
| Delhi NCR    |    ₹9.37M | ₹2.13M |        22.76% |
| Kolkata      |    ₹9.35M | ₹2.11M |        22.54% |
| Pune         |    ₹9.17M | ₹2.10M |        22.94% |
| Chennai      |    ₹9.04M | ₹2.06M |        22.76% |

Ahmedabad recorded the highest regional net sales at approximately **₹10.66 million**.

Chennai recorded the lowest regional net sales at approximately **₹9.04 million**.

Regional profit margins are relatively close, ranging from approximately **22.47% to 22.94%**.

Pune recorded the highest observed regional profit margin at approximately **22.94%**.

### Business Interpretation

Regional sales volumes vary more noticeably than regional profit margins.

This suggests that regional differences in sales scale are more pronounced than differences in profitability percentage within this dataset.

---

# 9. Employee Performance Findings

Employee-level analysis was performed using sales, profit, quantity, order items, order count, and profit margin.

Among the employees shown in the top-sales analysis:

**Anjali Thaman** recorded the highest net sales:

* Net Sales: ₹1,178,667.01
* Profit: ₹250,811.12
* Orders: 238
* Profit Margin: 21.28%

**Tanay Barad** recorded approximately ₹271,027 in profit among the employees shown.

Other employees with high observed profit include:

* Ucchal Kanda: approximately ₹267,580
* Devika Dhar: approximately ₹266,501
* Waida Saraf: approximately ₹265,642

### Business Interpretation

Employee-level analysis demonstrates that the employee with the highest net sales is not necessarily the employee with the highest profit.

Therefore, employee performance should be evaluated using multiple metrics rather than sales alone.

---

# 10. Payment Analysis Findings

## 10.1 Payment Method

Payment-method usage is relatively distributed across the six payment methods.

| Payment Method   | Transactions | Payment Amount |
| ---------------- | -----------: | -------------: |
| UPI              |        3,429 |        ₹16.84M |
| Wallet           |        3,383 |        ₹16.76M |
| Credit Card      |        3,331 |        ₹16.22M |
| Cash on Delivery |        3,316 |        ₹16.19M |
| Debit Card       |        3,276 |        ₹16.11M |
| Net Banking      |        3,265 |        ₹15.66M |

UPI has the highest transaction count with **3,429 transactions**.

## 10.2 Payment Status

| Payment Status | Transactions | Percentage |
| -------------- | -----------: | ---------: |
| Successful     |       16,105 |     80.53% |
| Refunded       |        1,493 |      7.46% |
| Failed         |        1,391 |      6.96% |
| Pending        |        1,011 |      5.06% |

Successful payments account for **80.53%** of payment transactions.

The remaining transactions are distributed across refunded, failed, and pending statuses.

### Business Interpretation

Payment analysis shows relatively balanced usage across payment methods.

It also identifies the distribution of successful and non-successful payment states, providing a basis for further operational analysis.

---

# 11. Order and Fulfillment Findings

## 11.1 Order Status

| Order Status | Orders | Percentage |
| ------------ | -----: | ---------: |
| Completed    | 14,134 |     70.67% |
| Shipped      |  1,971 |      9.86% |
| Pending      |  1,911 |      9.56% |
| Returned     |  1,013 |      5.07% |
| Cancelled    |    971 |      4.86% |

Completed orders represent **70.67%** of all orders.

## 11.2 Shipping and Delivery

| Metric               |  Count | Percentage |
| -------------------- | -----: | ---------: |
| Total Orders         | 20,000 |    100.00% |
| Orders Shipped       | 17,118 |     85.59% |
| Orders Not Shipped   |  2,882 |     14.41% |
| Orders Delivered     | 15,147 |     75.74% |
| Orders Not Delivered |  4,853 |     24.26% |

The missing shipping and delivery dates were intentionally preserved during cleaning because they represent incomplete fulfillment information rather than invalid values.

## 11.3 Delivery Duration

For orders where both shipping and delivery dates are available:

* Number of orders: 15,147
* Mean delivery duration: **4.02 days**
* Median delivery duration: **4 days**
* Minimum: **1 day**
* Maximum: **7 days**

### Business Interpretation

The majority of orders are completed, while the dataset also contains pending, returned, cancelled, and partially fulfilled orders.

For orders with complete fulfillment dates, delivery duration ranges from 1 to 7 days, with a median of 4 days.

---

# 12. Cross-Analysis Observations

Several observations become more useful when multiple EDA dimensions are considered together.

### Customer and Revenue

Repeat customers represent 91.06% of the customer base and contribute the majority of observed revenue and profit.

### Product and Profitability

Home Appliances produces the highest category net sales, while Sports records the highest category profit margin.

Therefore, sales contribution and profitability are not identical measures.

### Discount and Profitability

Higher discount levels are associated with progressively lower observed profit margins.

This relationship will be investigated further using statistical analysis.

### Region and Profitability

Regional net sales vary from approximately ₹9.04 million to ₹10.66 million, while regional profit margins remain relatively close.

### Sales and Time

Net sales increased substantially between 2023 and 2025.

The 2026 period is incomplete and should therefore be evaluated using a like-for-like period comparison before making annual performance conclusions.

### Fulfillment

The dataset contains both complete and incomplete fulfillment records.

Missing shipping and delivery dates were preserved because they represent meaningful operational states rather than data errors.

---

# 13. EDA Data Quality and Validation

The EDA validation confirmed:

* Revenue calculation is valid.
* Net Sales calculation is valid.
* Profit calculation is valid.
* Regional joins have zero unmatched records.
* Employee joins have zero unmatched records.
* The expected dataset row counts are maintained.
* No unexpected missing region or employee mappings were introduced during analysis.

Final dataset sizes:

| Dataset     | Records |
| ----------- | ------: |
| Regions     |      10 |
| Customers   |   5,000 |
| Products    |     500 |
| Employees   |     100 |
| Orders      |  20,000 |
| Order Items |  49,963 |
| Payments    |  20,000 |

---

# 14. EDA Limitations

The following limitations should be considered when interpreting the findings.

### 14.1 Synthetic Dataset

The dataset is synthetic and was generated specifically for the capstone project.

Therefore, the findings demonstrate the analytical workflow and business-analysis methodology rather than representing the actual performance of a real company.

### 14.2 2026 Partial-Year Data

The 2026 data does not represent a complete year.

Therefore, 2026 should not be directly interpreted against a full-year 2025 value.

### 14.3 Descriptive Analysis

EDA identifies patterns and relationships but does not establish causality.

For example, the observed relationship between discount percentage and profit margin does not prove that discounts alone caused the lower margins.

### 14.4 Customer Classification

Customer classification was corrected so that customers with zero orders are classified as `No Purchase` rather than `New`.

This distinction is important for accurate customer reporting.

---

# 15. Final EDA Summary

The EDA phase provides a descriptive view of the business across customers, sales trends, products, discounts, regions, employees, payments, and fulfillment.

The major observations are:

1. Repeat customers account for 91.06% of the customer base and contribute the majority of observed revenue and profit.
2. Total net sales are approximately ₹97.79 million with approximately ₹22.18 million in profit.
3. Net sales increased substantially from 2023 through 2025.
4. The 2026 dataset is incomplete and should be treated as a partial-year period.
5. Home Appliances generated the highest category net sales.
6. Sports recorded the highest category profit margin at 24.33%.
7. Higher discount levels are associated with progressively lower observed profit margins.
8. Ahmedabad recorded the highest regional net sales.
9. Regional profit margins are relatively close despite differences in sales volume.
10. Employee performance varies depending on whether sales, profit, order volume, or margin is considered.
11. UPI recorded the highest payment transaction count.
12. Successful payments represent 80.53% of payment transactions.
13. Completed orders represent 70.67% of all orders.
14. The median delivery duration among orders with complete shipping and delivery dates is 4 days.

The EDA findings provide the descriptive foundation for the next project phase: **Statistical Analysis**.

The statistical phase will investigate distributions, probability, confidence intervals, relationships between variables, and hypothesis tests to determine whether selected observed patterns have statistical support.

