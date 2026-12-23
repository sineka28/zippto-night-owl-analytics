# M3 – Business Questions and Answers

## Zippto Night Owl Analytics

**Track:** Data Analyst – India AI Open 2026  
**Analysis Period:** 28 September 2026 – 22 November 2026  
**Cities:** Bengaluru, Mumbai, Gurugram and Hyderabad

---

## 1. Analysis Scope and Definitions

The analysis uses the cleaned Zippto dataset.

The following definitions were applied:

- **Night orders:** Orders placed between 00:00 and 03:59 IST.
- **Day orders:** Orders placed during all other hours.
- **Since launch:** Orders placed on or after 28 September 2026, 00:00 IST.
- **Delivered orders:** Only valid delivered orders are included in order-performance metrics.
- **Refunds:** Refund records are retained separately and treated as negative GMV.
- **Duplicates and test orders:** Excluded from business analysis.

---

## 2. Answers to the 12 Business Questions

### Q1. How many delivered orders remain after cleaning?

**Answer: 316,981 delivered orders.**

This represents the final delivered-order count after duplicate removal, test-order exclusion and data standardization across the full observation period.

### Q2. What is the net GMV by city since launch?

Net GMV is calculated as gross GMV plus the negative refund GMV.

| City | Gross GMV | Refund GMV | Net GMV |
|---|---:|---:|---:|
| Bengaluru | ₹32,768,928.70 | -₹645,156.96 | ₹32,123,771.74 |
| Mumbai | ₹29,750,190.00 | -₹586,162.51 | ₹29,164,027.49 |
| Gurugram | ₹17,351,666.92 | -₹334,294.26 | ₹17,017,372.66 |
| Hyderabad | ₹17,133,019.82 | -₹317,167.30 | ₹16,815,852.52 |

**Highest net GMV:** Bengaluru.

### Q3. What percentage of delivered orders since launch were night orders?

**Answer: 16.89%.**

Night delivered orders: 29,343.

Day delivered orders: 144,383.

Formula:

Night share = Night delivered orders / Total delivered orders × 100.

### Q4. What is the average order value (AOV) for night and day orders?

| Order Period | Average Order Value |
|---|---:|
| Night | ₹475.08 |
| Day | ₹575.30 |

Night orders have a lower average order value than daytime orders.

### Q5. What is the on-time delivery percentage for night and day orders?

| Order Period | On-time Delivery |
|---|---:|
| Night | 80.31% |
| Day | 66.58% |

Night deliveries achieved a higher on-time percentage in the observed dataset.

### Q6. What is the contribution margin per order for night and day?

| Metric | Day | Night |
|---|---:|---:|
| Delivered orders | 144,383 | 29,343 |
| Total contribution | ₹13,699,481.55 | -₹714,893.05 |
| Contribution per order | ₹94.88 | -₹24.36 |

Contribution includes the applicable rider, packaging and night store costs.

Night store costs were allocated at the individual store-night level across orders handled by each night-enabled store.

**Finding:** Day operations are contribution-positive, while night operations are contribution-negative.

### Q7. Which city has the most negative contribution per night order?

**Answer: Hyderabad.**

| City | Night Orders | Contribution per Night Order |
|---|---:|---:|
| Bengaluru | 10,070 | -₹4.69 |
| Mumbai | 8,973 | -₹12.34 |
| Gurugram | 5,239 | -₹53.49 |
| Hyderabad | 5,061 | -₹54.67 |

Hyderabad has the weakest night contribution per order.

### Q8. What is the night repeat rate?

**Answer: 85.72%.**

Among customers who placed at least one night order since launch, 85.72% placed two or more night orders.

Night-ordering customers: 8,968.

Formula:

Night repeat rate = Customers with 2 or more night orders / Customers with at least 1 night order × 100.

### Q9. What is the refund rate for night and day orders?

Refund rate is calculated as refunded GMV divided by gross GMV, expressed as a percentage.

| Order Period | Refund Rate |
|---|---:|
| Night | 2.72% |
| Day | 1.81% |

Night orders have a higher refund rate than daytime orders.

### Q10. How many duplicate order rows were removed?

**Answer: 3,685 duplicate order rows.**

Repeated order IDs were identified and deduplicated, retaining one record per order ID.

The 1,127 exact duplicate rows were a subset of these repeated records and were not counted again.

### Q11. How many raw rows had timestamps originally stamped in UTC?

**Answer: 102,224 rows.**

These records came from the legacy POS source system. Their UTC timestamps were converted to Asia/Kolkata time before time-based analysis.

### Q12. What was the effect of free delivery on night orders per assigned user?

The randomized experiment compared customers assigned to free delivery with customers assigned to the control group.

| Metric | Control | Free Delivery |
|---|---:|---:|
| Assigned users | 20,902 | 21,098 |
| Users with night orders | 4,426 | 4,542 |
| Night orders | 13,589 | 15,754 |
| Night orders per assigned user | 0.6501 | 0.7467 |
| Night conversion | 21.18% | 21.53% |

**Relative lift in night orders per assigned user: 14.85%.**

Statistical findings:

- Mean difference: 0.0966 additional night orders per assigned user.
- Welch's t-test p-value: 1.66 × 10⁻¹⁰.
- 95% confidence interval: 0.067 to 0.126 additional night orders per assigned user.

The results indicate a statistically significant increase in night-order frequency for the free-delivery group.

---

## 3. Key Business Insights

1. Bengaluru generated the highest net GMV since launch.
2. Night orders represented approximately 16.89% of delivered orders since launch.
3. Night AOV was lower than day AOV.
4. Night delivery had a higher observed on-time percentage.
5. Day operations generated positive contribution, while night operations generated negative contribution.
6. Hyderabad recorded the weakest night contribution per order.
7. A high proportion of night customers also made repeat night purchases.
8. Night refunds were proportionally higher than day refunds.
9. Free delivery increased night-order frequency by approximately 14.85% per assigned user.

---

## 4. Calculation Methodology

The following calculation logic was applied:

| Metric | Calculation |
|---|---|
| Net GMV | Gross GMV + Negative refund GMV |
| Night order share | Night delivered orders / Total delivered orders × 100 |
| AOV | Delivered-order GMV / Delivered orders |
| On-time percentage | On-time delivered orders / Delivered orders × 100 |
| Contribution per order | Total contribution / Delivered orders |
| Night repeat rate | Customers with 2+ night orders / Customers with 1+ night order × 100 |
| Refund rate | Absolute refunded GMV / Gross GMV × 100 |
| Experiment lift | (Free group mean − Control group mean) / Control group mean × 100 |

Financial calculations use the cost assumptions supplied with the challenge dataset. Night fixed store costs are handled at the store-night level, including any zero-order store-nights.

---

## 5. Conclusion

The business analysis shows that Zippto's night-delivery initiative has generated meaningful demand and repeat customer activity.

However, night operations remain contribution-negative despite the positive demand response to free delivery.

The results support a selective strategy focused on city-level optimization, operational efficiency and improved night unit economics before full-scale expansion.
