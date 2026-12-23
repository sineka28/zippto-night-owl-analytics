# Zippto Night Owl Analytics
### Evaluating Late-Night Delivery Profitability, Customer Behaviour and Business Growth

**A data-driven investigation of Zippto's midnight-to-4 AM delivery experiment.**

[![Project](https://img.shields.io/badge/Project-Data%20Analytics-blue)](https://github.com/sineka28/zippto-night-owl-analytics)
[![Track](https://img.shields.io/badge/Track-Data%20Analyst-purple)](https://github.com/sineka28/zippto-night-owl-analytics)
[![Status](https://img.shields.io/badge/Status-In%20Progress-orange)](https://github.com/sineka28/zippto-night-owl-analytics)

---

## 1. Project Overview

Zippto, a 10-minute grocery delivery platform, introduced midnight-to-4 AM delivery across four cities. As part of this initiative, a randomly selected group of users received free delivery.

This project investigates whether late-night delivery operations generate sustainable business value or create additional operational losses.

Using data analytics, SQL, Python and statistical experimentation, we evaluate profitability, customer behaviour, operational performance and the impact of free delivery.

The ultimate objective is to develop evidence-based recommendations that help Zippto make informed business decisions about its late-night delivery strategy.

## 2. Business Problem

Zippto faces an important business decision:

**Are late-night orders making or losing money?**

The finance team is concerned about operational expenses and contribution margins, while the growth team believes late-night delivery can improve customer engagement, ordering frequency and retention.

Our analysis aims to evaluate both perspectives using the provided business dataset.

Rather than looking at order volume alone, this project examines the relationship between revenue, discounts, refunds, operational costs and customer behaviour.

## 3. Project Objectives

- Evaluate the profitability of late-night delivery operations.
- Calculate contribution margin across cities and hour bands.
- Understand customer ordering patterns and repeat behaviour.
- Compare night-time and daytime operational performance.
- Evaluate the impact of free delivery through experiment analysis.
- Identify operational inefficiencies and financial risks.
- Develop actionable, data-backed recommendations for business decision-makers.

## 4. Dataset Overview

The challenge provides approximately 300,000 order records covering 16 weeks of operations.

The dataset includes:

- Order transaction records.
- Customer information.
- Store information.
- Rider information.
- Experiment assignment data.
- Rider operating costs by hour.
- Store operating costs and packaging costs.

The dataset also includes refund transactions, promotional discounts, timestamp variations and data-quality issues that require systematic investigation.

**Data source:** Zippto Night Owl challenge dataset.

The raw data will be preserved separately from the cleaned and transformed datasets to maintain reproducibility and auditability.

## 5. Business Questions

The analysis addresses all 12 questions provided in the challenge.

1. **Delivered Orders:** How many delivered orders remain after applying the required data-cleaning rules across all 16 weeks?

2. **Net GMV by City:** What is the net GMV for each city since launch, ranked from highest to lowest?

3. **Night Order Share:** What percentage of orders since launch were placed between midnight and 4 AM?

4. **Average Order Value:** How does the average order value compare between night and day orders since launch?

5. **On-Time Delivery:** How does on-time delivery performance differ between night and day orders?

6. **Contribution Margin:** What is the contribution margin per order for night and day operations after accounting for discounts, rider costs, packaging and night store operating costs?

7. **City-Level Night Losses:** Which city has the most negative contribution margin per night order?

8. **Night Repeat Rate:** Among customers with at least one night order since launch, what percentage placed two or more night orders?

9. **Refund Rate:** How does refunded GMV as a percentage of GMV compare between night and day orders?

10. **Duplicate Records:** How many duplicate order rows were identified and removed?

11. **UTC Timestamps:** How many raw records contain timestamps recorded in UTC?

12. **Free-Delivery Experiment:** How do night orders per assigned user compare between the free-delivery and control groups since launch, and what is the percentage lift?

Each question will have a documented answer, supporting calculation and corresponding SQL query or reproducible analytical code.

## 6. Analytical Methodology

### 6.1 Data Quality and Preparation

Data quality is the foundation of this project.

The cleaning process will cover:

- Duplicate order identification and removal.
- City spelling standardisation.
- UTC and IST timestamp identification and conversion.
- Test-order identification and exclusion.
- Refund transaction identification and correct treatment.
- Delivered-order filtering.
- Missing-value and inconsistent-record investigation.
- Before-and-after data quality reporting.

Every identified issue will be documented with the number of affected records, the correction applied and its impact on the final dataset.

### 6.2 Business and Financial Analysis

We will evaluate the financial performance of late-night delivery operations using:

- Gross Merchandise Value (GMV).
- Net GMV after refunds.
- Net revenue after discounts, based on the challenge's cost definitions.
- Average Order Value (AOV).
- Rider cost per order.
- Packaging cost per order.
- Night store operating costs.
- Contribution margin per order.

Contribution margin will be evaluated across cities and hour bands.

Fixed night store costs will also account for store-nights with zero orders, ensuring that operational expenses are not overlooked.

The objective is to identify whether night operations are margin-positive or margin-negative and determine the major drivers of profitability.

### 6.3 Customer Behaviour Analysis

Customer behaviour will be investigated through:

- Night versus day ordering patterns.
- Customer ordering frequency.
- Night-time repeat rate.
- Customer engagement after the launch.
- Ordering behaviour across different cities.
- Potential changes in daytime ordering among night-time customers.

### 6.4 Experiment Analysis

A controlled experiment was conducted in which randomly selected users received free delivery.

The analysis will compare the free-delivery and control groups.

Key evaluation areas:

- Randomisation balance checks.
- Night orders per assigned user.
- Conversion rate.
- Customer ordering frequency.
- Average Order Value.
- Contribution margin.
- Percentage lift between experiment groups.
- Statistical significance.
- Confidence intervals.
- Week-by-week treatment effects and novelty-effect investigation.

The objective is to determine whether free delivery creates meaningful incremental demand and whether that demand is financially sustainable.

## 7. Business Intelligence Dashboard

An interactive dashboard will be developed to present the most important business metrics in an accessible format.

### Key Dashboard Metrics

- Total delivered orders.
- GMV and net GMV.
- Average Order Value.
- Contribution margin per order.
- Night and day order distribution.
- Customer repeat rate.
- On-time delivery percentage.
- Refund rate.
- Free-delivery experiment performance.

### Interactive Filters

Users will be able to explore the analysis using:

- City.
- Hour band.
- Week.
- Experiment group.

The dashboard will support detailed comparisons and drill-down analysis to help business decision-makers identify operational and financial trends.

## 8. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data processing and analysis |
| Pandas | Data cleaning and transformation |
| NumPy | Numerical operations |
| SQL | Business questions and metric calculations |
| Statistical Methods | Experiment evaluation |
| Google Colab | Development environment |
| Streamlit | Interactive dashboard |
| Plotly | Data visualisation |
| GitHub | Version control and documentation |

## 9. Repository Structure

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
│
├── requirements.txt
├── README.md
└── .gitignore
```

*The repository structure may be refined as implementation progresses.*

## 10. Project Deliverables

The final submission will include:

- Reproducible data-cleaning and analysis notebooks.
- Complete data-quality audit documentation.
- SQL queries answering all 12 business questions.
- Business and financial analysis.
- Statistical experiment evaluation.
- Interactive business intelligence dashboard.
- Final analytical report.
- One-page CFO decision memo.
- AI usage and validation documentation.
- Project setup and reproducibility instructions.

## 11. AI Usage and Validation

AI-assisted tools may support code development, analytical exploration and documentation.

However, all important outputs will be independently validated.

Our approach will document:

- Where AI assisted the development process.
- How generated code and analytical results were checked.
- What errors or limitations were identified.
- How incorrect outputs were corrected.
- Where independent analytical judgement was necessary.

The objective is to use AI responsibly while maintaining analytical accuracy and transparency.

## 12. Project Status

**Current Phase:** Project Setup and Documentation

| Milestone | Status |
|---|---|
| GitHub repository creation | Completed |
| Project README documentation | Completed |
| Dataset inspection | Pending |
| Data quality audit | Pending |
| Data cleaning and transformation | Pending |
| Business and financial analysis | Pending |
| Experiment evaluation | Pending |
| SQL business questions | Pending |
| Interactive dashboard | Pending |
| Final analytical report | Pending |
| CFO decision memo | Pending |
| Final validation and submission | Pending |

*Project status will be updated as each milestone is completed and validated.*

## 13. Reproducibility and Data Integrity

Reproducibility and analytical transparency are essential to this project.

The repository will maintain:

- Documented data-cleaning decisions.
- Reproducible analytical workflows.
- Corresponding SQL queries.
- Consistent metric definitions.
- Validation checks for important calculations.
- Clearly documented assumptions and limitations.

All reported metrics and business conclusions will be traceable to the processed dataset and supporting code.

Raw data will be maintained separately and will not be modified during analysis.

## 14. Final Objective

To deliver a comprehensive, evidence-based business assessment that helps Zippto determine whether its late-night delivery operations should be continued, modified or expanded.

The final recommendation will consider both financial sustainability and customer growth rather than relying on order volume alone.

---

**Project:** Zippto Night Owl Analytics  
**Competition:** India AI Open 2026  
**Track:** Data Analyst (Gen AI)  
**Development:** Individual Project  
**Repository:** [GitHub - Zippto Night Owl Analytics](https://github.com/sineka28/zippto-night-owl-analytics)

**Building data-driven insights for better business decisions.**
