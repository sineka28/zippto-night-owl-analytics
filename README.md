# 🌙 Zippto Night Owl Analytics

### Evaluating Late-Night Delivery Profitability, Customer Behaviour and Business Growth

**A data-driven investigation of Zippto's midnight-to-4 AM delivery experiment across four Indian cities.**

[![Project](https://img.shields.io/badge/Project-Data%20Analytics-blue)](https://github.com/sineka28/zippto-night-owl-analytics)
[![Track](https://img.shields.io/badge/Track-Data%20Analyst-purple)](https://github.com/sineka28/zippto-night-owl-analytics)
[![Dashboard](https://img.shields.io/badge/Dashboard-Live-success)](https://zippto-night-owl-analytics-srfxzf7vdoktdr6nzzyyj6.streamlit.app/)

**Competition:** India AI Open 2026  
**Track:** Data Analyst (Gen AI)  
**Development:** Individual Project  
**Analysis Period:** 28 September 2026 – 22 November 2026

---

## 🚀 Project Links

| Resource | Link |
|---|---|
| GitHub Repository | [View Source Code](https://github.com/sineka28/zippto-night-owl-analytics) |
| Live Dashboard | [Open Interactive Dashboard](https://zippto-night-owl-analytics-srfxzf7vdoktdr6nzzyyj6.streamlit.app/) |
| Final Project Report | [View Final Report (PDF)](docs/reports/zippto_night_owl_final_report.pdf) |
| CFO Decision Memo | [Read CFO Memo](docs/reports/cfo_memo.md) |
| Python Analysis Notebook | [Open Analysis Notebook](01_data_quality_audit.ipynb) |
| Analysis Queries | [View Calculation Documentation](docs/reports/analysis_queries.md) |

---

# 1. Project Overview

Zippto, a 10-minute grocery delivery platform, introduced midnight-to-4 AM delivery across four cities: Bengaluru, Mumbai, Gurugram and Hyderabad.

As part of the initiative, a randomly selected group of customers received free delivery.

The central business question is:

**Does late-night delivery generate sustainable business value, or does it increase operational losses?**

This project evaluates the initiative using Python, Pandas, statistical analysis and interactive visualizations.

The analysis focuses on:

- Night and daytime delivery performance.
- City-level financial performance.
- Customer ordering and repeat behaviour.
- Contribution margins and operational costs.
- The impact of free delivery on night-order frequency.
- The financial sustainability of night operations.

The objective is to help business decision-makers distinguish demand growth from profitable incremental demand.

# 2. Dataset Overview

The challenge dataset contains 340,249 original order records and supporting customer, store, rider and experiment information.

### Source datasets

| Dataset | Purpose |
|---|---|
| `orders.csv` | Order transaction records |
| `customers.csv` | Customer information |
| `stores.csv` | Store details and night enablement |
| `riders.csv` | Rider information |
| `experiment_assignment.csv` | Randomized experiment assignments |
| `cost_rider_by_hour.csv` | Hourly rider operating costs |
| `cost_sheet.json` | Financial assumptions |

The original data included duplicate records, inconsistent city names, mixed timestamp formats, test orders and refund transactions.

The provided dataset was processed and analyzed in Google Colab. Raw challenge data is not redistributed in this repository.

# 3. Analysis Definitions

- **Night:** Orders placed between 00:00 and 03:59 IST.
- **Day:** Orders placed during all other hours.
- **Since launch:** Orders placed on or after 28 September 2026, 00:00 IST.
- **Delivered orders:** Valid delivered orders after the specified cleaning rules.
- **Refund GMV:** Refund transactions represented as negative GMV.

All time-based analysis uses standardized Asia/Kolkata timestamps.

---

# PROJECT DELIVERABLES

# M1 – Data Quality and Cleaning

## Objective

To inspect, standardize, clean and validate the supplied dataset before business analysis.

### Cleaning procedures

1. Identified repeated order IDs and removed duplicate records.
2. Excluded test orders.
3. Standardized inconsistent city names.
4. Converted UTC timestamps to Asia/Kolkata time.
5. Reconciled refund transactions with original delivered orders.
6. Validated the final cleaned dataset.

### Data quality results

| Metric | Result |
|---|---:|
| Original raw rows | 340,249 |
| Exact duplicate rows | 1,127 |
| Repeated order IDs | 3,685 |
| Duplicate order rows removed | 3,685 |
| Test orders excluded | 917 |
| Final cleaned rows | 335,647 |
| Final delivered orders | 316,981 |
| Raw UTC-stamped rows | 102,224 |
| Remaining duplicate order IDs | 0 |

**Important:** The 1,127 exact duplicate rows were a subset of the 3,685 repeated order IDs. They were not added again when calculating duplicate rows removed.

### Final cleaned status distribution

| Order Status | Rows |
|---|---:|
| Delivered | 316,981 |
| Refunded | 10,005 |
| Cancelled | 8,661 |
| **Total** | **335,647** |

### Supporting documents

- [Data Quality Report](docs/reports/data_quality_report.md)
- [Data Quality Audit CSV](docs/reports/data_quality_report.csv)
- [Data Cleaning Strategy](docs/data_cleaning_strategy.md)
- [Data Dictionary](docs/data_dictionary.md)

# M2 – Night Delivery Unit Economics

## Objective

To determine whether night delivery operations are financially sustainable compared with daytime operations.

### Financial assumptions

| Component | Assumption |
|---|---:|
| Gross margin on goods | 22% |
| Packaging cost per order | ₹7 |
| Night store cost per store per night | ₹2,300 |
| Rider cost | Varies by delivery hour |

Net revenue is calculated using:

`Net Revenue = 22% × (GMV − Discount) + Delivery Fee`

Contribution is calculated after deducting rider costs, packaging costs and applicable night store costs.

Fixed night store costs were allocated at the individual store-night level.

### Day vs Night financial performance

| Metric | Day | Night |
|---|---:|---:|
| Delivered orders | 144,383 | 29,343 |
| Total contribution | ₹13,699,481.55 | -₹714,893.05 |
| Contribution per order | ₹94.88 | -₹24.36 |
| Average Order Value | ₹575.30 | ₹475.08 |

### Night store cost allocation audit

| Metric | Result |
|---|---:|
| Night-enabled stores | 16 |
| Calendar nights | 56 |
| Eligible store-nights | 896 |
| Total fixed store cost | ₹2,060,800 |
| Store-nights with orders | 896 |
| Store-nights without orders | 0 |
| Unallocated zero-order cost | ₹0 |

The total allocated fixed store cost matched the expected fixed cost of ₹2,060,800.

### City-level night profitability

| City | Night Orders | Contribution per Night Order |
|---|---:|---:|
| Bengaluru | 10,070 | -₹4.69 |
| Mumbai | 8,973 | -₹12.34 |
| Gurugram | 5,239 | -₹53.49 |
| Hyderabad | 5,061 | -₹54.67 |

Bengaluru was closest to night profitability, while Hyderabad recorded the most negative contribution per night order.

### Supporting documents

- [Night Unit Economics Report](docs/reports/unit_economics_report.md)
- [Night City Economics CSV](docs/reports/final_night_city_economics.csv)
- [Store-Night Cost Audit CSV](docs/reports/store_night_cost_audit.csv)
- [Order-Level Financial Data – Part 1](docs/reports/final_financial_orders_part1.csv)
- [Order-Level Financial Data – Part 2](docs/reports/final_financial_orders_part2.csv)

# M3 – Business Questions and Answers

The analysis addresses all 12 business questions provided in the challenge.

### Final business results

| Question | Answer |
|---|---|
| Q1 – Cleaned delivered orders | 316,981 |
| Q2 – Highest net GMV city | Bengaluru |
| Q3 – Night order share | 16.89% |
| Q4 – Night AOV | ₹475.08 |
| Q4 – Day AOV | ₹575.30 |
| Q5 – Night on-time delivery | 80.31% |
| Q5 – Day on-time delivery | 66.58% |
| Q6 – Night contribution per order | -₹24.36 |
| Q6 – Day contribution per order | ₹94.88 |
| Q7 – Worst night contribution city | Hyderabad |
| Q8 – Night repeat rate | 85.72% |
| Q9 – Night refund rate | 2.72% |
| Q9 – Day refund rate | 1.81% |
| Q10 – Duplicate rows removed | 3,685 |
| Q11 – Raw UTC-stamped rows | 102,224 |
| Q12 – Free-delivery frequency lift | 14.85% |

### Net GMV by city since launch

| Rank | City | Net GMV |
|---:|---|---:|
| 1 | Bengaluru | ₹32,123,771.74 |
| 2 | Mumbai | ₹29,164,027.49 |
| 3 | Gurugram | ₹17,017,372.66 |
| 4 | Hyderabad | ₹16,815,852.52 |

### Supporting documents

- [Business Questions and Answers](docs/reports/business_questions_answers.md)
- [Machine-Readable Business Answers](docs/reports/business_answers.csv)
- [Analysis Queries and Calculation Logic](docs/reports/analysis_queries.md)

# M4 – Free-Delivery Experiment Readout

## Objective

To evaluate whether free delivery increased night-order frequency among randomly assigned customers and whether the additional demand improved financial performance.

### Experiment group comparison

| Metric | Control | Free Delivery |
|---|---:|---:|
| Assigned users | 20,902 | 21,098 |
| Users with night orders | 4,426 | 4,542 |
| Night orders | 13,589 | 15,754 |
| Night orders per assigned user | 0.6501 | 0.7467 |
| Night conversion | 21.18% | 21.53% |
| Day orders per assigned user | 3.4213 | 3.4539 |
| Night AOV | ₹474.54 | ₹475.54 |
| Day AOV | ₹574.03 | ₹576.54 |
| Contribution per assigned user | ₹316.41 | ₹301.97 |
| Night contribution per assigned user | -₹7.26 | -₹26.69 |

### Statistical findings

| Statistical Measure | Result |
|---|---:|
| Relative lift in night-order frequency | 14.85% |
| Mean difference | 0.0966 orders per assigned user |
| Welch's t-test p-value | 1.66 × 10⁻¹⁰ |
| 95% confidence interval | 0.06696–0.12619 |
| City randomization balance p-value | 0.4925 |

The experiment demonstrated a statistically significant increase in night-order frequency for the free-delivery group.

However, the free-delivery group had lower observed contribution per assigned user than the control group.

### Weekly promotional trend

The corrected weekly analysis included all assigned users, including customers with zero night orders.

| Week | Relative Lift |
|---|---:|
| Week 1 | 36.57% |
| Week 2 | 27.19% |
| Week 3 | 12.05% |
| Week 4 | 14.42% |
| Week 5 | 10.19% |
| Week 6 | 12.51% |
| Week 7 | 7.47% |
| Week 8 | -0.03% |

The promotional lift declined during the observation period and approached zero in the final observed week.

Weekly comparisons are descriptive and were not individually tested for statistical significance.

### Supporting documents

- [Experiment Readout](docs/reports/experiment_readout.md)
- [Experiment Group Results](docs/reports/experiment_results.csv)
- [Experiment Statistical Results](docs/reports/experiment_statistics.csv)
- [City Randomization Balance](docs/reports/randomization_city_balance.csv)
- [Corrected Weekly Experiment](docs/reports/weekly_experiment_corrected.csv)
- [Weekly Experiment Lift](docs/reports/weekly_experiment_lift.csv)

# M5 – Interactive Business Intelligence Dashboard

## Live Dashboard

[🌐 Open Zippto Night Owl Analytics Dashboard](https://zippto-night-owl-analytics-srfxzf7vdoktdr6nzzyyj6.streamlit.app/)

The interactive dashboard was developed using Streamlit and Plotly.

### Dashboard sections

| Section | Features |
|---|---|
| Overview | KPI cards, day/night performance, AOV and contribution |
| City Analysis | Net GMV and night contribution by city |
| Experiment Analysis | Experiment lift, statistical results and weekly trends |
| Operational Costs | Night store cost allocation audit |

The city selector filters the city-level charts. Overall and experiment metrics remain all-city summaries.

The deployed dashboard presents validated summary-level values embedded in the application rather than dynamically recalcul
