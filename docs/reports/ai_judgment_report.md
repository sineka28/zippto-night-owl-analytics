# M7 – AI Usage, Judgment and Validation Report

## Zippto Night Owl Analytics

**Competition:** India AI Open 2026  
**Track:** Data Analyst  
**Analysis Period:** 28 September 2026 – 22 November 2026

---

## 1. Purpose

This report documents how AI-assisted tools were used during the Zippto Night Owl Analytics project.

The objective was to use AI to improve development efficiency while ensuring that business conclusions were supported by actual dataset calculations, statistical tests and validation checks.

AI-generated outputs were treated as suggestions requiring verification rather than automatically accepted as correct.

## 2. Where AI Was Used

AI assistance was used in the following areas:

| Project Area | AI Assistance |
|---|---|
| Data Quality | Helped structure data-cleaning and validation workflows |
| Data Processing | Assisted with Python and Pandas code |
| Business Analysis | Helped organize calculations for the 12 business questions |
| Unit Economics | Assisted with contribution calculations and cost-allocation logic |
| Experiment Analysis | Helped implement statistical tests and confidence intervals |
| Dashboard | Assisted with Streamlit application development and visualizations |
| Documentation | Helped prepare business reports and project documentation |

AI assistance was primarily used for code development, analytical exploration, explanation and documentation.

## 3. Important Analytical Corrections

Several issues were identified during the development and validation process.

### 3.1 Duplicate Record Interpretation

The data contained:

- 1,127 exact duplicate rows.
- 3,685 repeated order IDs.
- 7,370 rows associated with repeated order IDs before deduplication.

The exact duplicate rows were a subset of the repeated order IDs.

They were not added together when calculating the number of duplicate order rows removed.

**Corrected result:** 3,685 duplicate order rows removed.

### 3.2 Timestamp Standardization

Two timestamp formats were identified:

- App records used local IST timestamps.
- Legacy POS records used UTC timestamps.

The UTC timestamps were converted into Asia/Kolkata time before calculating day and night performance.

**Validation result:** 102,224 raw rows were originally UTC-stamped.

### 3.3 Night Store Cost Allocation

An earlier contribution calculation did not correctly allocate fixed store costs at the individual store-night level.

The calculation was corrected so that the ₹2,300 fixed cost was allocated to the orders handled by each night-enabled store for each eligible night.

The corrected audit covered:

- 16 night-enabled stores.
- 56 calendar nights.
- 896 eligible store-nights.
- ₹2,060,800 total fixed night store cost.
- Zero store-nights without orders.

The total allocated store cost matched the expected fixed cost.

This correction changed the interpretation of night profitability.

**Final corrected result:** Night contribution was -₹714,893.05, or -₹24.36 per night order.

### 3.4 Weekly Experiment Denominator

An earlier weekly experiment calculation included only customers who had already placed night orders.

This excluded assigned customers with zero night orders and overstated the weekly order-frequency comparison.

The calculation was corrected to include all assigned users in each experiment group's denominator.

The corrected analysis showed that the promotional lift declined over the eight observed weeks, reaching approximately zero in the final week.

### 3.5 Experiment Assignment Timing

Assignment timestamps and order timestamps were checked in IST.

- Assignment timestamp: 28 September 2026, 00:00 IST.
- Earliest observed order: 28 September 2026, 00:00:28 IST.

All observed orders occurred after the recorded assignment timestamp.

This was an important validation before interpreting the experiment results.

## 4. Independent Validation Methods

Important calculations were checked using Python and Pandas outputs.

| Validation Area | Validation Method |
|---|---|
| Duplicate records | Checked repeated order IDs after cleaning |
| City standardization | Checked for unmapped city values |
| Timestamps | Checked timezone conversion and missing timestamps |
| Refund treatment | Matched refund records to original delivered orders |
| Store cost allocation | Compared allocated and expected fixed costs |
| Experiment assignment | Compared assignment and order timestamps |
| Randomization balance | Used a chi-square test across cities |
| Experiment impact | Used Welch's independent-samples t-test |
| Confidence interval | Calculated a 95% interval for the mean difference |

Important calculations were reconciled with saved analysis outputs before being included in the reports and dashboard.

## 5. Final Analytical Results Reviewed

The final results included:

| Metric | Validated Result |
|---|---:|
| Cleaned delivered orders, all 16 weeks | 316,981 |
| Night order share since launch | 16.89% |
| Night AOV | ₹475.08 |
| Day AOV | ₹575.30 |
| Night contribution per order | -₹24.36 |
| Day contribution per order | ₹94.88 |
| Night repeat rate | 85.72% |
| Free-delivery frequency lift | 14.85% |
| Experiment p-value | 1.66 × 10⁻¹⁰ |
| City randomization balance p-value | 0.4925 |

The experiment demonstrated a statistically significant increase in night-order frequency.

However, the free-delivery group had lower observed contribution per assigned user than the control group.

The two findings were considered together rather than treating increased order volume as proof of improved financial performance.

## 6. Where Independent Analytical Judgment Was Necessary

AI-generated code and explanations could not independently determine the correct business interpretation.

Analytical judgement was necessary to:

1. Distinguish exact duplicate rows from repeated order IDs.
2. Apply the correct timezone before classifying night orders.
3. Retain refund records as negative GMV rather than reversing their sign.
4. Allocate fixed operating costs at the correct store-night level.
5. Include zero-order assigned users in experiment frequency calculations.
6. Separate statistical significance from commercial importance.
7. Avoid recommending expansion based only on higher order volume.
8. Communicate limitations instead of presenting baseline forecasts as validated predictions.

These decisions materially influenced the final business conclusions.

## 7. AI Limitations and Risks

The project identified several limitations of AI-assisted analysis:

- Generated code may implement an incorrect denominator or aggregation level.
- Financial conclusions can be misleading when fixed costs are allocated incorrectly.
- Statistical significance does not automatically establish profitability.
- A short observation period cannot establish long-term retention.
- A declining weekly trend does not independently prove a novelty effect.
- Forecast outputs depend on the underlying assumptions and should not be treated as guaranteed outcomes.

AI assistance therefore required testing, correction and careful interpretation.

## 8. Responsible AI Usage

The project followed these principles:

- Use supplied challenge data as the basis for reported results.
- Do not treat AI-generated numbers as evidence without calculation.
- Preserve business definitions and supplied cost assumptions.
- Verify critical outputs with reproducible code.
- Disclose analytical limitations.
- Avoid overstating causal conclusions.
- Keep business recommendations connected to observed evidence.

## 9. Overall Business Judgment

The analysis found that free delivery increased night-order frequency by 14.85%.

However, current night operations generated negative contribution of ₹24.36 per order.

Bengaluru was closest to night profitability, while Hyderabad recorded the most negative night contribution per order.

The evidence supports improving night unit economics and conducting targeted experiments rather than expanding blanket free-delivery promotions.

## 10. Final Conclusion

AI-assisted development accelerated coding, analysis and documentation throughout the project.

However, accurate business decisions depended on validating the calculations, identifying incorrect assumptions, correcting analytical logic and interpreting results carefully.

The project demonstrates that AI is most useful in analytics when combined with reproducible calculations, critical thinking, statistical validation and responsible business judgement.

**Final principle: AI can assist analysis, but evidence and independent judgement must determine the business decision.**
