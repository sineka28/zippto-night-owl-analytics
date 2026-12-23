# 🌙 Zippto Night Owl Analytics

### Evaluating Late-Night Delivery Profitability, Customer Behaviour and Business Growth

A data-driven investigation of Zippto's midnight-to-4 AM delivery experiment across Bengaluru, Mumbai, Gurugram and Hyderabad.

**Competition:** India AI Open 2026  
**Track:** Data Analyst  
**Project Type:** Individual Analytics Project  
**Analysis Period:** 28 September – 22 November 2026

---

## 🚀 Live Dashboard

**Explore the interactive dashboard:**

[🌐 Open Zippto Night Owl Analytics Dashboard](https://zippto-night-owl-analytics-srfxzf7vdoktdr6nzzyyj6.streamlit.app/)

The dashboard presents business performance, city-level profitability, free-delivery experiment findings and night store cost allocation.

---

## 1. Project Overview

Zippto, a 10-minute grocery delivery platform, introduced midnight-to-4 AM delivery across four cities. A randomly selected group of customers received free delivery as part of an experiment.

The central business question is:

**Does late-night delivery create sustainable business value, or does it increase operational losses?**

This project evaluates the initiative using data cleaning, business analytics, financial calculations, customer behaviour analysis, statistical experimentation and interactive visualization.

The objective is to help business decision-makers understand both demand growth and financial sustainability.

## 2. Business Objectives

- Evaluate night and daytime delivery performance.
- Calculate net GMV and contribution margins.
- Identify city-level profitability differences.
- Analyse night customer repeat behaviour.
- Evaluate the impact of free delivery.
- Investigate operational costs and refund patterns.
- Provide evidence-based recommendations for business decisions.

## 3. Dataset Overview

The challenge dataset contains 340,249 original order records and supporting information covering approximately 16 weeks.

### Source files

| Dataset | Purpose |
|---|---|
| orders.csv | Order transactions |
| customers.csv | Customer information |
| stores.csv | Store details and night enablement |
| riders.csv | Rider information |
| experiment_assignment.csv | Randomized experiment assignments |
| cost_rider_by_hour.csv | Hourly rider costs |
| cost_sheet.json | Financial assumptions |

The analysis addresses duplicate records, test orders, inconsistent city names, UTC timestamps, refunds and operational cost allocation.

## 4. Data Cleaning and Quality

The data quality process included:

- Duplicate order identification and removal.
- Test-order exclusion.
- City name standardization.
- UTC-to-IST timestamp conversion.
- Refund reconciliation.
- Delivered-order validation.
- Final duplicate verification.

### Final data quality results

| Metric | Result |
|---|---:|
| Original raw rows | 340,249 |
| Duplicate order rows removed | 3,685 |
| Test orders excluded | 917 |
| Final cleaned rows | 335,647 |
| Final delivered orders | 316,981 |
| Raw UTC-stamped rows | 102,224 |
| Remaining duplicate order IDs | 0 |

The 1,127 exact duplicate rows were a subset of the 3,685 repeated order IDs and were not counted again.

## 5. Business Analysis – 12 Questions

The project answers all 12 business questions provided in the challenge.

### Key findings

| Business Metric | Result |
|---|---:|
| Delivered orders after cleaning, all 16 weeks | 316,981 |
| Night order share since launch | 16.89% |
| Night AOV | ₹475.08 |
| Day AOV | ₹575.30 |
| Night on-time delivery | 80.31% |
| Day on-time delivery | 66.58% |
| Night contribution per order | -₹24.36 |
| Day contribution per order | ₹94.88 |
| Night repeat rate | 85.72% |
| Night refund rate | 2.72% |
| Day refund rate | 1.81% |
| Duplicate rows removed | 3,685 |
| Raw UTC-stamped rows | 102,224 |

### Net GMV by city

| City | Net GMV |
|---|---:|
| Bengaluru | ₹32,123,771.74 |
| Mumbai | ₹29,164,027.49 |
| Gurugram | ₹17,017,372.66 |
| Hyderabad | ₹16,815,852.52 |

Bengaluru generated the highest net GMV since launch.

## 6. Unit Economics

The financial analysis follows the supplied challenge cost assumptions.

- Gross margin on goods: 22%.
- Packaging cost per order: ₹7.
- Night store cost per store per night: ₹2,300.
- Rider costs vary by delivery hour.

Fixed night store costs were allocated at the individual store-night level.

### Day vs Night contribution

| Metric | Day | Night |
|---|---:|---:|
| Delivered orders | 144,383 | 29,343 |
| Total contribution | ₹13,699,481.55 | -₹714,893.05 |
| Contribution per order | ₹94.88 | -₹24.36 |

### Night store cost validation

| Metric | Result |
|---|---:|
| Night-enabled stores | 16 |
| Calendar nights | 56 |
| Eligible store-nights | 896 |
| Total fixed store cost | ₹2,060,800 |
| Zero-order store-nights | 0 |
| Unallocated zero-order cost | ₹0 |

The total allocated fixed store cost matched the expected cost.

### City-level night profitability

| City | Night Orders | Contribution per Order |
|---|---:|---:|
| Bengaluru | 10,070 | -₹4.69 |
| Mumbai | 8,973 | -₹12.34 |
| Gurugram | 5,239 | -₹53.49 |
| Hyderabad | 5,061 | -₹54.67 |

Hyderabad recorded the most negative night contribution per order, while Bengaluru was closest to profitability.

## 7. Free-Delivery Experiment

The experiment compared randomly assigned control and free-delivery customers.

| Metric | Control | Free Delivery |
|---|---:|---:|
| Assigned users | 20,902 | 21,098 |
| Users with night orders | 4,426 | 4,542 |
| Night orders | 13,589 | 15,754 |
| Night orders per assigned user | 0.6501 | 0.7467 |
| Night conversion | 21.18% | 21.53% |

### Statistical results

| Measure | Result |
|---|---:|
| Relative lift | 14.85% |
| Mean difference | 0.0966 orders per assigned user |
| Welch's t-test p-value | 1.66 × 10⁻¹⁰ |
| 95% confidence interval | 0.067–0.126 |
| City randomization balance p-value | 0.4925 |

The free-delivery group demonstrated a statistically significant increase in night-order frequency.

However, the group had lower observed contribution per assigned user than the control group.

The weekly promotional lift declined over the observation period and approached zero in the final week.

This suggests that increased order volume alone does not establish improved financial performance.

## 8. Major Business Insights

1. Night delivery generated meaningful customer demand.
2. Night AOV was lower than daytime AOV.
3. Night on-time delivery was higher than daytime on-time delivery in the observed dataset.
4. Night operations remained contribution-negative.
5. Hyderabad and Gurugram require stronger cost optimization.
6. Free delivery increased night-order frequency by 14.85%.
7. The free-delivery group's observed contribution per assigned user was lower.
8. Weekly promotional lift declined during the observation period.

## 9. Final Business Recommendation

**Recommendation: Continue selectively, optimize operations and delay full-scale expansion.**

Zippto should:

- Avoid blanket free-delivery promotions.
- Prioritize operational improvements in Bengaluru and Mumbai.
- Investigate rider costs and store utilization in Hyderabad and Gurugram.
- Improve night basket value.
- Track contribution per order and customer repeat activity.
- Continue controlled promotional experiments.

The objective should be sustainable incremental demand with positive contribution margins rather than order growth alone.

## 10. Interactive Dashboard

The Streamlit dashboard includes four sections:

| Dashboard Section | Main Features |
|---|---|
| Overview | KPI cards, AOV, day/night performance and contribution |
| City Analysis | Net GMV and night contribution comparisons |
| Experiment Analysis | Treatment lift, statistical results and weekly trends |
| Operational Costs | Night store cost allocation audit |

**Live application:** [Zippto Night Owl Analytics](https://zippto-night-owl-analytics-srfxzf7vdoktdr6nzzyyj6.streamlit.app/)

**Dashboard implementation:** `dashboard/app.py`

The current dashboard uses validated summary values embedded in the application. The city selector filters city-level charts; overall and experiment metrics remain all-city summaries.

## 11. AI Usage and Analytical Judgment

AI-assisted tools supported code development, analytical exploration, statistical implementation, visualization and documentation.

Important findings were independently checked using Python, Pandas and statistical validation.

Key corrections included:

- Distinguishing exact duplicate rows from repeated order IDs.
- Standardizing timestamps before night/day classification.
- Correcting store-night fixed cost allocation.
- Including zero-order assigned users in weekly experiment denominators.
- Validating experiment assignment timing.
- Separating statistical significance from business profitability.

AI-generated outputs were treated as suggestions and checked against calculated results.

The project documents AI usage, corrections, analytical limitations and independent business judgement in the AI Judgment Report.

## 12. Repository Structure

```text
zippto-night-owl-analytics/
│
├── dashboard/
│   └── app.py
│
├── docs/
│   ├── data_cleaning_strategy.md
│   ├── data_dictionary.md
│   │
│   └── reports/
│       ├── ai_judgment_report.md
│       ├── analysis_queries.md
│       ├── business_answers.csv
│       ├── business_questions_answers.md
│       ├── cfo_memo.md
│       ├── data_quality_report.csv
│       ├── data_quality_report.md
│       ├── experiment_readout.md
│       ├── experiment_results.csv
│       ├── experiment_statistics.csv
│       ├── final_financial_orders_part1.csv
│       ├── final_financial_orders_part2.csv
│       ├── final_night_city_economics.csv
│       ├── randomization_city_balance.csv
│       ├── store_night_cost_audit.csv
│       ├── unit_economics_report.md
│       ├── weekly_experiment_corrected.csv
│       └── weekly_experiment_lift.csv
│
├── requirements.txt
├── README.md
└── .gitignore
```

The detailed order-level financial output is split into two CSV files for repository storage.

## 13. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data processing and analysis |
| Pandas | Data cleaning and aggregation |
| NumPy | Numerical operations |
| SciPy | Statistical testing |
| Streamlit | Interactive dashboard |
| Plotly | Data visualization |
| Google Colab | Analysis environment |
| GitHub | Version control and documentation |

## 14. Running the Dashboard Locally

### Prerequisites

- Python 3.10 or later.
- Git.

### Installation

Clone the repository:

```bash
git clone https://github.com/sineka28/zippto-night-owl-analytics.git
cd zippto-night-owl-analytics
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Launch the application:

```bash
streamlit run dashboard/app.py
```

The dashboard will be available at the local Streamlit address shown in the terminal.

## 15. Project Deliverables

| Deliverable | Status |
|---|---|
| M1 – Data Quality Report | Completed |
| M2 – Unit Economics Report | Completed |
| M3 – Business Questions and Answers | Completed |
| M4 – Experiment Readout | Completed |
| M5 – Interactive Dashboard | Deployed |
| M6 – CFO Decision Memo | Completed |
| M7 – AI Judgment Report | Completed |

## 16. Analytical Limitations

- The observation period does not establish long-term customer retention.
- Weekly experiment trends are descriptive.
- Contribution differences between experiment groups have not been separately tested for statistical significance.
- The baseline forecast, where applicable, should not be considered a validated predictive model.
- Dashboard values are summary-level and are not dynamically recalculated from the order-level CSV files.
- Night profitability does not independently establish incremental profitability compared with a no-night-delivery counterfactual.

All recommendations should be interpreted within these limitations.

## 17. Final Conclusion

The analysis demonstrates that Zippto's night-delivery initiative generated meaningful demand and that free delivery increased night-order frequency.

However, current night operations remain contribution-negative.

The evidence supports selective continuation, cost optimization and targeted experiments rather than unrestricted expansion.

**The central business lesson: Growth should be measured not only by additional orders, but also by the sustainable contribution those orders generate.**

---

**Project:** Zippto Night Owl Analytics  
**Competition:** India AI Open 2026  
**Track:** Data Analyst  
**Development:** Individual Project

**Building data-driven insights for better business decisions.**
