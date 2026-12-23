# M4 – Free-Delivery Experiment Readout

## 1. Objective

This experiment evaluates whether offering free delivery increases night-order frequency and whether the additional demand improves business profitability.

The experiment compares customers randomly assigned to a free-delivery group with customers assigned to a control group.

**Analysis period:** 28 September 2026 – 22 November 2026.

## 2. Experiment Design and Data Validation

| Item | Result |
|---|---|
| Control users | 20,902 |
| Free-delivery users | 21,098 |
| Total assigned users | 42,000 |
| Assignment timestamp | 28 September 2026, 00:00 IST |
| Earliest observed order | 28 September 2026, 00:00:28 IST |

All observed orders occurred after the recorded assignment timestamp.

The experiment assignment was checked for city-level balance using a chi-square test.

**Chi-square p-value: 0.4925**

There is no statistically significant evidence of city-level assignment imbalance.

## 3. Order Frequency and Conversion

| Metric | Control | Free Delivery |
|---|---:|---:|
| Assigned users | 20,902 | 21,098 |
| Users with night orders | 4,426 | 4,542 |
| Night orders | 13,589 | 15,754 |
| Night orders per assigned user | 0.6501 | 0.7467 |
| Night conversion | 21.18% | 21.53% |
| Day orders per assigned user | 3.4213 | 3.4539 |

Free delivery increased night orders per assigned user by approximately **14.85%**.

The conversion difference was smaller, suggesting that increased repeat ordering contributed to the overall frequency increase.

## 4. Statistical Significance

Welch's independent-samples t-test was used to compare night orders per assigned user.

| Statistical Measure | Result |
|---|---:|
| Control mean | 0.650129 |
| Free-delivery mean | 0.746706 |
| Mean difference | 0.096577 |
| Relative lift | 14.85% |
| Welch's t-test p-value | 1.66 × 10⁻¹⁰ |
| 95% confidence interval | 0.06696 – 0.12619 |

The p-value is substantially below 0.05.

The experiment provides strong statistical evidence that free delivery increased night-order frequency during the observed period.

## 5. Average Order Value

| Metric | Control | Free Delivery |
|---|---:|---:|
| Night AOV | ₹474.54 | ₹475.54 |
| Day AOV | ₹574.03 | ₹576.54 |

The average order value was slightly higher in the free-delivery group for both periods.

However, the increase in AOV should not be interpreted as proof of improved profitability.

## 6. Contribution and Financial Impact

| Metric | Control | Free Delivery |
|---|---:|---:|
| Total contribution per assigned user | ₹316.41 | ₹301.97 |
| Night contribution per assigned user | -₹7.26 | -₹26.69 |
| Night contribution per night order | -₹11.17 | -₹35.74 |

Although free delivery increased night-order frequency, the free-delivery group had lower observed contribution per assigned user.

Night contribution per assigned user was also more negative in the free-delivery group.

These are descriptive group comparisons. A separate statistical test of the contribution difference is required before claiming a statistically significant financial impact.

## 7. Weekly Experiment Trend

The corrected weekly analysis includes all assigned customers in each weekly denominator, including customers with zero night orders.

| Week | Control Night Orders per User | Free-Delivery Night Orders per User | Relative Lift |
|---|---:|---:|---:|
| 1 | 0.0794 | 0.1084 | 36.57% |
| 2 | 0.0789 | 0.1003 | 27.19% |
| 3 | 0.0851 | 0.0954 | 12.05% |
| 4 | 0.0790 | 0.0904 | 14.42% |
| 5 | 0.0801 | 0.0883 | 10.19% |
| 6 | 0.0815 | 0.0917 | 12.51% |
| 7 | 0.0819 | 0.0880 | 7.47% |
| 8 | 0.0843 | 0.0842 | -0.03% |

### Interpretation

The promotional lift was strongest during the first two weeks and declined over the observation period.

By the eighth week, the difference in night orders per assigned user was practically zero.

This pattern is consistent with a diminishing promotional effect or possible novelty effect. However, weekly comparisons are descriptive and were not separately tested for statistical significance.

## 8. Key Findings

1. Free delivery increased night-order frequency by 14.85%.
2. The increase was statistically significant.
3. Night conversion improved by only approximately 0.35 percentage points.
4. The night AOV difference between the groups was small.
5. The free-delivery group had lower observed contribution per assigned user.
6. Night contribution per order was more negative in the free-delivery group.
7. Weekly promotional lift declined and approached zero in the final week.
8. City-level randomization balance showed no significant imbalance.

## 9. Business Recommendations

- Avoid automatically extending blanket free delivery to all night customers.
- Test targeted promotions for customers and locations with stronger contribution potential.
- Monitor incremental contribution alongside order frequency.
- Investigate rider costs and store utilization during night hours.
- Continue controlled testing to measure longer-term customer behaviour.
- Evaluate promotional effects separately across cities and customer segments.

## 10. Analytical Limitations

- The experiment covers the available observation period and does not establish long-term retention.
- Weekly lift comparisons are descriptive, not individually statistically significant tests.
- The contribution comparisons shown here have not been separately tested for statistical significance.
- The observed financial difference should not be interpreted as a fully isolated causal effect without further financial analysis.
- The weekly pattern may reflect promotional wear-off, changing demand or other time-related factors.

## 11. Final Experiment Conclusion

The free-delivery experiment successfully increased night-order frequency among assigned users, with a statistically significant relative lift of 14.85%.

However, this demand increase did not translate into better observed contribution per assigned user.

Zippto should therefore focus on profitable incremental demand rather than maximizing promotional order volume.

**Final recommendation:** Continue controlled experimentation, reduce blanket promotional spending and prioritize sustainable night-delivery unit economics.
