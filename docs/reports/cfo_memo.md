# Zippto Night Owl Analytics
## CFO Decision Memo

**Project:** Evaluating Late-Night Delivery Profitability, Customer Behaviour and Business Growth  
**Analysis Period:** 28 September 2026 – 22 November 2026  
**Prepared for:** Zippto Chief Financial Officer  
**Track:** Data Analyst – India AI Open 2026

---

## 1. Executive Summary

Zippto introduced midnight-to-4 AM grocery delivery across Bengaluru, Mumbai, Gurugram and Hyderabad. The initiative aimed to increase customer engagement and generate additional revenue during late-night hours.

The analysis reveals two important findings:

1. Free delivery significantly increased night-order frequency among assigned users.
2. Despite increased demand, night operations generated negative contribution margins.

The results suggest that demand generation is working, but the current operating model is not financially sustainable.

**Recommendation:** Continue night delivery selectively, optimize operating costs and test targeted promotions instead of expanding blanket free-delivery offers.

---

## 2. Key Business Findings

### Overall Performance

| Metric | Day | Night |
|---|---:|---:|
| Delivered orders | 144,383 | 29,343 |
| Average Order Value | ₹575.30 | ₹475.08 |
| On-time delivery | 66.58% | 80.31% |
| Contribution per order | ₹94.88 | -₹24.36 |
| Refund rate | 1.81% | 2.72% |

Night orders represented approximately **16.89%** of delivered orders since launch.

Night AOV was lower than daytime AOV, and night refunds represented a higher percentage of gross merchandise value.

### Night Unit Economics

- Night delivered orders: 29,343
- Night order-level contribution: -₹714,893.05
- Night fixed store costs: ₹2,060,800
- Zero-order store-night costs: ₹0
- Total night contribution: -₹714,893.05
- Contribution per night order: **-₹24.36**

The fixed store cost was allocated at the individual store-night level across the orders handled by each night-enabled store.

All 896 eligible store-nights recorded orders.

---

## 3. City-Level Night Profitability

| City | Night Orders | Contribution per Night Order |
|---|---:|---:|
| Bengaluru | 10,070 | -₹4.69 |
| Mumbai | 8,973 | -₹12.34 |
| Gurugram | 5,239 | -₹53.49 |
| Hyderabad | 5,061 | -₹54.67 |

### Key Observations

- **Bengaluru** has the strongest night contribution performance and is closest to profitability.
- **Mumbai** also performs better than the other two cities but remains unprofitable.
- **Gurugram and Hyderabad** have significantly weaker night contribution margins.
- Hyderabad is the worst-performing city by contribution per night order.

These differences suggest that a uniform operating strategy across all four cities may not be appropriate.

---

## 4. Free-Delivery Experiment Analysis

The experiment compared customers randomly assigned to a free-delivery group with customers assigned to a control group.

### Experiment Results

| Metric | Control | Free Delivery |
|---|---:|---:|
| Assigned users | 20,902 | 21,098 |
| Users with night orders | 4,426 | 4,542 |
| Night orders | 13,589 | 15,754 |
| Night orders per assigned user | 0.6501 | 0.7467 |
| Night conversion | 21.18% | 21.53% |

### Statistical Findings

- Relative lift in night orders per assigned user: **14.85%**
- Mean difference: 0.0966 additional night orders per assigned user
- Welch's t-test p-value: 1.66 × 10⁻¹⁰
- 95% confidence interval: 0.067–0.126

The experiment indicates a statistically significant increase in night-order frequency in the free-delivery group.

However, the difference in customer conversion was relatively small. The increase in overall order frequency suggests that repeat ordering contributed to the observed lift.

### Weekly Experiment Trend

The weekly lift declined over the observation period:

- Week 1: 36.57%
- Week 2: 27.19%
- Week 3: 12.05%
- Week 4: 14.42%
- Week 5: 10.19%
- Week 6: 12.51%
- Week 7: 7.47%
- Week 8: -0.03%

The declining trend suggests that the initial promotional effect weakened over time.

Weekly comparisons are descriptive and should not be interpreted as individually statistically significant without additional testing.

---

## 5. Customer Behaviour

Among customers who placed at least one night order:

- Night-ordering customers: 8,968
- Customers who also placed daytime orders: 7,740
- Night customers also ordering during daytime: 86.31%

This indicates substantial overlap between night and daytime purchasing behaviour.

Night delivery may therefore serve existing customers' additional needs rather than exclusively acquiring a separate customer segment.

Further analysis is needed to establish whether night delivery creates incremental customer value or shifts orders from daytime periods.

---

## 6. Major Business Risks

1. **Negative contribution margin:** Night operations currently lose approximately ₹24.36 per delivered order.
2. **Promotion dependency:** Free delivery increases demand, but the weekly lift declines.
3. **Lower night AOV:** Night baskets generate lower average order value than daytime baskets.
4. **Higher refund rate:** Night refunds account for a larger share of gross merchandise value.
5. **City-level differences:** Hyderabad and Gurugram require operational improvements before expansion.
6. **Long-term sustainability:** Increased order frequency does not automatically translate into higher profitability.

---

## 7. Strategic Recommendations

### Recommendation 1: Avoid Blanket Free Delivery

Do not extend free delivery permanently to all night customers. Test targeted offers based on customer behaviour, location and contribution potential.

### Recommendation 2: Prioritize Stronger Markets

Focus operational improvement efforts on Bengaluru and Mumbai, where night contribution is relatively stronger.

### Recommendation 3: Improve Weak Markets

Investigate rider costs, staffing, order density, store utilization and refund reasons in Hyderabad and Gurugram.

### Recommendation 4: Improve Night Basket Value

Test relevant product bundles, minimum basket thresholds and carefully measured promotions to improve average order value.

### Recommendation 5: Monitor Profitability

Track the following metrics weekly:

- Night contribution per order
- Night AOV
- Rider cost per order
- Refund rate
- Repeat night-order frequency
- Free-delivery incremental contribution
- City-level profitability

### Recommendation 6: Continue Controlled Testing

Run a longer experiment to understand whether promotional demand translates into sustained customer behaviour and positive incremental contribution.

---

## 8. Final CFO Decision

**Decision: Continue selectively, optimize operations and delay full-scale expansion.**

The free-delivery experiment demonstrates that promotional incentives can increase night-order frequency. However, current night operations remain contribution-negative.

Zippto should prioritize improving unit economics, reducing operational costs and identifying profitable city-level opportunities before committing to a permanent expansion.

The objective should not simply be to maximize night orders. It should be to generate **sustainable incremental demand with positive contribution margins**.

---

## 9. Analytical Limitations

- The analysis covers the available observation period and does not establish long-term customer retention.
- Weekly experiment trends are descriptive; separate weekly significance tests were not performed.
- The forecast is a baseline projection and should not be treated as a validated predictive model.
- Contribution calculations depend on the supplied cost assumptions and refund treatment.
- Night profitability does not by itself establish incremental profitability relative to a no-night-delivery counterfactual.

**Final takeaway:** Zippto has demonstrated demand potential for night delivery, but profitability must improve before scaling the initiative.
