# Zippto Night Owl Analytics
### Evaluating Late-Night Delivery Profitability, Customer Behaviour and Business Growth

**A data-driven investigation of Zippto's midnight-to-4 AM delivery experiment.**

## Project Overview

Zippto, a 10-minute grocery delivery platform, introduced midnight-to-4 AM delivery across four cities. As part of the experiment, a randomly selected group of users received free delivery.

This project investigates whether late-night operations create sustainable business value or increase operational losses.

The analysis evaluates profitability, customer behaviour, operational performance and the impact of free delivery through data analytics and statistical experimentation.

## Business Problem

Zippto faces an important business decision:

**Are late-night orders making or losing money?**

The finance team is concerned about operational costs, while the growth team believes late-night delivery can improve customer engagement and retention.

Our objective is to evaluate both perspectives using evidence from the provided dataset.

## Project Objectives

- Evaluate late-night delivery profitability.
- Analyse contribution margin across cities and time periods.
- Understand customer ordering and repeat behaviour.
- Compare night-time and daytime operational performance.
- Measure the impact of free delivery using experiment data.
- Develop actionable recommendations for business decision-makers.

## Key Business Questions

The analysis addresses all 12 questions provided in the challenge:

1. Total delivered orders after data cleaning.
2. Net GMV by city since launch.
3. Percentage of orders placed during night hours.
4. Average order value during night and day.
5. On-time delivery performance during night and day.
6. Contribution margin per order during night and day.
7. City with the most negative night contribution margin.
8. Night-time customer repeat rate.
9. Refund rate during night and day.
10. Duplicate order rows removed.
11. Raw records containing UTC timestamps.
12. Free-delivery experiment performance compared with the control group.

## Technical Stack

| Technology | Purpose |
|---|---|
| Python | Data processing and analysis |
| Pandas & NumPy | Data cleaning and transformation |
| SQL | Business analysis and metric calculations |
| Statistical Methods | Experiment evaluation |
| Google Colab | Development environment |
| Streamlit | Interactive dashboard |
| Plotly | Data visualisation |
| GitHub | Version control and documentation |

## Analytical Methodology

### 1. Data Quality and Preparation
- Duplicate identification and removal.
- City name standardisation.
- Timestamp and timezone validation.
- Test-order identification.
- Refund transaction handling.
- Delivered-order filtering.
- Before-and-after data quality reporting.

### 2. Business and Financial Analysis
- GMV and net revenue analysis.
- Average order value.
- Rider and packaging costs.
- Night store operating costs.
- Contribution margin by city and hour band.

### 3. Experiment Analysis
- Randomisation validation.
- Free-delivery versus control comparison.
- Customer conversion and ordering frequency.
- Average order value and contribution margin.
- Statistical significance and confidence intervals.
- Week-by-week novelty effect analysis.

### 4. Business Intelligence Dashboard
An interactive dashboard will provide insights into:
- Orders and GMV.
- Average order value.
- Contribution margin per order.
- Customer repeat rate.
- On-time delivery performance.
- City, week, hour-band and experiment-group comparisons.

## Repository Structure

```text
zippto-night-owl-analytics/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   ├── 01_data_quality_audit.ipynb
│   ├── 02_business_analysis.ipynb
│   └── 03_experiment_analysis.ipynb
│
├── sql/
│   └── business_questions.sql
│
├── src/
│   ├── data_cleaning.py
│   ├── metrics.py
│   └── analysis.py
│
├── dashboard/
│   └── app.py
│
├── reports/
│   ├── final_report.pdf
│   └── cfo_memo.pdf
│
├── tests/
├── requirements.txt
├── README.md
└── .gitignore
```

## Project Deliverables

- Reproducible data-cleaning and analysis notebooks.
- SQL queries answering all 12 business questions.
- Statistical experiment evaluation.
- Interactive business dashboard.
- Final analytical report.
- One-page CFO decision memo.
- Documentation of AI usage and validation.

## Project Status

**Current phase:** Repository and project setup.

| Milestone | Status |
|---|---|
| GitHub repository creation | Completed |
| Project documentation | In Progress |
| Dataset inspection | Pending |
| Data quality audit | Pending |
| Business analysis | Pending |
| Experiment evaluation | Pending |
| Dashboard development | Pending |
| Final report | Pending |

## Reproducibility

The project will include the required source code, documented methodology, dependencies and instructions to reproduce the analysis.

All reported metrics and business conclusions will be validated against the cleaned dataset and corresponding analytical queries.

## Final Objective

To deliver an evidence-based business assessment that helps Zippto determine whether its late-night delivery operations should be continued, modified or expanded.

---

**Project:** Zippto Night Owl Analytics  
**Track:** Data Analyst (Gen AI)  
**Competition:** India AI Open 2026  
**Development:** Individual Project
