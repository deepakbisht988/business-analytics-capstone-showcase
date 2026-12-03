# Statistical Findings

## 6.8 Statistical Findings

### 6.8.1 Statistical Analysis Objective

The statistical analysis was conducted to quantify the behavior of key business metrics and identify statistically significant relationships within the synthetic business analytics dataset.

The analysis covered:

1. Descriptive statistics
2. Distribution analysis
3. Probability analysis
4. 95% confidence intervals
5. Hypothesis Test 1
6. Hypothesis Test 2
7. Correlation analysis

The analysis was performed at the order-item level using 49,963 observations.

---

## 6.8.2 Descriptive Statistics Findings

The main transaction-level metrics showed the following descriptive characteristics:

| Metric        |      Mean |    Median |   Std Dev |  Minimum |   Maximum |
| ------------- | --------: | --------: | --------: | -------: | --------: |
| Quantity      |      3.01 |      3.00 |      1.41 |     1.00 |      5.00 |
| Unit Price    |   ₹690.62 |   ₹689.14 |   ₹405.40 |   ₹15.37 | ₹1,544.80 |
| Revenue       | ₹2,076.79 | ₹1,605.44 | ₹1,664.25 |   ₹15.37 | ₹7,724.00 |
| Net Sales     | ₹1,957.16 | ₹1,507.26 | ₹1,575.83 |   ₹12.30 | ₹7,724.00 |
| Cost          | ₹1,513.22 | ₹1,186.80 | ₹1,196.65 |   ₹11.21 | ₹4,991.70 |
| Profit        |   ₹443.93 |   ₹291.48 |   ₹453.07 | -₹368.80 | ₹2,846.20 |
| Profit Margin |    21.55% |    21.94% |     9.16% |   -8.69% |    37.50% |

The mean quantity was approximately 3 units per order item.

The average net sales value was approximately ₹1,957.16, while the median was ₹1,507.26. The difference between the mean and median indicates that higher-value transactions influence the average.

Mean profit was ₹443.93 compared with a median of ₹291.48. Profit therefore showed greater variation than quantity and unit price.

The dataset also contained some negative-profit observations, with the minimum profit being -₹368.80.

---

## 6.8.3 Distribution Findings

Skewness analysis showed different distribution patterns across the major business variables.

| Variable      | Skewness | Distribution Observation   |
| ------------- | -------: | -------------------------- |
| Quantity      |  -0.0049 | Approximately symmetric    |
| Unit Price    |   0.0719 | Approximately symmetric    |
| Net Sales     |   0.9630 | Positively skewed          |
| Profit        |   1.6397 | Strongly positively skewed |
| Profit Margin |  -0.4123 | Slightly negatively skewed |

Quantity was approximately symmetric because the generated values were concentrated between 1 and 5 units.

Net sales showed positive skewness, meaning that a smaller number of higher-value order items increased the upper tail of the distribution.

Profit showed the highest positive skewness at 1.6397. This indicates that most observations were concentrated at relatively lower profit values while a smaller number of transactions generated substantially higher profits.

IQR-based analysis identified potential statistical outliers in:

* Net Sales: 686 observations, approximately 1.37%
* Profit: 2,353 observations, approximately 4.71%
* Profit Margin: 240 observations, approximately 0.48%

These observations were treated as potential statistical outliers rather than automatically being removed because extreme business values can represent legitimate transactions.

---

## 6.8.4 Probability Findings

Empirical probabilities were calculated directly from the observed dataset.

| Event                                      | Probability |
| ------------------------------------------ | ----------: |
| Order item received a discount             |      59.81% |
| Order item generated positive profit       |      98.25% |
| Order item generated negative profit       |       1.75% |
| Profit margin ≥ 30%                        |      20.34% |
| Order item was in the top 25% of net sales |      25.00% |
| Payment was successful                     |      80.53% |
| Order was completed                        |      70.67% |
| Positive profit given a discount           |      97.08% |
| Profit margin ≥ 30% given no discount      |      37.02% |

These values represent empirical probabilities within the synthetic dataset. They should not be interpreted as forecasts or guaranteed future probabilities.

Approximately 59.81% of order-item observations received some level of discount.

Approximately 98.25% of order-item observations generated positive profit, while 1.75% generated negative profit.

The conditional probability results also show differences between groups. For example, the observed probability of achieving a profit margin of at least 30% was 37.02% among order items with no discount.

---

## 6.8.5 95% Confidence Interval Findings

95% confidence intervals were calculated for key transaction-level metrics using the t-distribution.

| Variable      |      Mean | Lower 95% CI | Upper 95% CI |        Margin of Error |
| ------------- | --------: | -----------: | -----------: | ---------------------: |
| Net Sales     | ₹1,957.16 |    ₹1,943.34 |    ₹1,970.97 |                 ₹13.82 |
| Profit        |   ₹443.93 |      ₹439.96 |      ₹447.90 |                  ₹3.97 |
| Profit Margin |    21.55% |       21.47% |       21.63% | 0.08 percentage points |
| Quantity      |    3.0052 |       2.9928 |       3.0176 |                 0.0124 |

The confidence intervals are relatively narrow because the analysis contains 49,963 observations.

For example, the estimated mean net sales is ₹1,957.16, with a 95% confidence interval from approximately ₹1,943.34 to ₹1,970.97.

The mean profit estimate is ₹443.93, with a 95% confidence interval from approximately ₹439.96 to ₹447.90.

---

## 6.8.6 Hypothesis Test 1 — Discount Status vs Net Sales

### Objective

The first hypothesis test examined whether mean net sales differed between order items that received a discount and those that did not.

### Hypotheses

**Null Hypothesis (H₀):**

The mean net sales is the same for discounted and non-discounted order items.

**Alternative Hypothesis (H₁):**

The mean net sales differs between discounted and non-discounted order items.

A significance level of α = 0.05 was used.

### Results

| Metric         | No Discount | Discounted |
| -------------- | ----------: | ---------: |
| Sample Size    |      20,082 |     29,881 |
| Mean Net Sales |   ₹2,071.74 |  ₹1,880.14 |
| Std Dev        |   ₹1,656.71 |  ₹1,514.22 |

The observed mean difference was approximately ₹191.60.

The Welch independent two-sample t-test produced:

* t-statistic = 13.1156
* p-value = 3.22 × 10⁻³⁹
* α = 0.05

Since the p-value is below the significance level, the null hypothesis was rejected.

### Statistical Finding

There is statistically significant evidence that mean net sales differs between discounted and non-discounted order items in this dataset.

The observed mean net sales was higher for the no-discount group.

This result indicates an association between discount status and observed net sales values. It does not establish that discounts themselves caused the difference.

---

## 6.8.7 Hypothesis Test 2 — Discount Level vs Profit

### Objective

The second hypothesis test examined whether mean profit differed between low/no-discount and high-discount order items.

The groups were defined as:

* Low/No Discount: discount percentage ≤ 5%
* High Discount: discount percentage ≥ 15%

The 10% discount group was excluded from this comparison.

### Hypotheses

**Null Hypothesis (H₀):**

The mean profit is the same for low/no-discount and high-discount order items.

**Alternative Hypothesis (H₁):**

The mean profit differs between low/no-discount and high-discount order items.

A significance level of α = 0.05 was used.

### Results

| Metric      | Low/No Discount | High Discount |
| ----------- | --------------: | ------------: |
| Sample Size |          32,442 |         7,492 |
| Mean Profit |         ₹521.36 |       ₹220.16 |
| Std Dev     |         ₹486.07 |       ₹281.83 |

The observed mean difference was approximately ₹301.19.

The Welch independent two-sample t-test produced:

* t-statistic = 71.2207
* p-value < 0.001
* α = 0.05

Since the p-value is below the significance level, the null hypothesis was rejected.

### Statistical Finding

There is statistically significant evidence that mean profit differs between low/no-discount and high-discount order items in this dataset.

The observed mean profit was higher in the low/no-discount group.

As with the first hypothesis test, this is evidence of a statistical difference between the groups and should not be interpreted as proof of a causal effect.

---

## 6.8.8 Correlation Findings

Pearson correlation analysis was performed on nine numerical business variables.

The strongest observed positive correlations included:

| Variable Pair                  | Correlation |
| ------------------------------ | ----------: |
| Revenue and Net Sales          |      0.9949 |
| Revenue and Cost               |      0.9886 |
| Net Sales and Cost             |      0.9837 |
| Net Sales and Profit           |      0.8800 |
| Revenue and Profit             |      0.8492 |
| Cost and Profit                |      0.7802 |
| Unit Price and Revenue         |      0.7330 |
| Unit Price and Net Sales       |      0.7293 |
| Unit Price and Cost            |      0.7156 |
| Discount % and Discount Amount |      0.6697 |

The strongest negative correlations included:

| Variable Pair                     | Correlation |
| --------------------------------- | ----------: |
| Discount % and Profit Margin      |     -0.5728 |
| Discount Amount and Profit Margin |     -0.3189 |
| Discount % and Profit             |     -0.2697 |
| Discount % and Net Sales          |     -0.0761 |
| Unit Price and Discount %         |     -0.0014 |

The strongest negative relationship was between discount percentage and profit margin, with a Pearson correlation of -0.5728.

This indicates a moderate negative linear association in the dataset.

Several of the very strong positive correlations are expected because the variables are mathematically related. For example, revenue is calculated from quantity and unit price, while net sales is derived from revenue and discount amount.

Therefore, these correlations should not be interpreted as independent business discoveries or causal relationships.

---

## 6.8.9 Overall Statistical Findings

The statistical analysis produced the following major findings:

1. The average order-item quantity was approximately 3 units.
2. Mean net sales was ₹1,957.16, while median net sales was ₹1,507.26.
3. Mean profit was ₹443.93, with a median of ₹291.48.
4. Profit showed the highest positive skewness among the major metrics, with skewness of 1.6397.
5. Approximately 98.25% of order-item observations generated positive profit.
6. Approximately 59.81% of order-item observations received a discount.
7. The estimated mean net sales had a 95% confidence interval of approximately ₹1,943.34–₹1,970.97.
8. The estimated mean profit had a 95% confidence interval of approximately ₹439.96–₹447.90.
9. The first hypothesis test found a statistically significant difference in mean net sales between discounted and non-discounted observations.
10. The second hypothesis test found a statistically significant difference in mean profit between low/no-discount and high-discount observations.
11. Discount percentage had a negative correlation with profit margin (r = -0.5728).
12. Revenue, net sales, cost, and profit showed very strong positive correlations because these metrics are mathematically related.

---

## 6.8.10 Statistical Interpretation Limitations

The statistical results should be interpreted within the scope of the project.

The dataset is a synthetic business dataset created for analytical and interview demonstration purposes. Therefore, the results should not be interpreted as representing an actual company's customers, sales, or market behavior.

The hypothesis tests identify statistical differences between observed groups but do not establish causality.

The correlation analysis measures linear association and does not establish cause-and-effect relationships.

The probability values are empirical probabilities calculated from the available observations rather than forecasts of future business outcomes.

The 95% confidence intervals quantify uncertainty around sample means under the assumptions of the statistical method; they do not guarantee that a future observation will fall inside the interval.

Potential outliers were identified using the IQR method but were not automatically removed because they may represent legitimate high-value or high-profit transactions.

---

## 6.8.11 Statistical Validation

All major statistical analysis components were validated during the notebook workflow:

* Descriptive statistics validation — Passed
* Distribution analysis validation — Passed
* Probability analysis validation — Passed
* 95% confidence interval validation — Passed
* Hypothesis Test 1 validation — Passed
* Hypothesis Test 2 validation — Passed
* Correlation analysis validation — Passed

The statistical analysis therefore passed the planned validation checks for the project.

---

## 6.8.12 Final Statistical Conclusion

The statistical analysis provides a quantitative view of transaction behavior, profitability, discount patterns, and relationships among key business metrics.

The analysis identified statistically significant differences between discount groups and a meaningful negative association between discount percentage and profit margin.

At the same time, the analysis distinguishes statistical association from causation and recognizes the synthetic nature of the dataset.

These statistical findings will later support the business interpretation, dashboard development, and recommendation sections of the overall project.

