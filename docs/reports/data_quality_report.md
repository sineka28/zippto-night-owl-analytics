# M1 – Data Quality and Cleaning Report

## 1. Objective

The objective of this stage was to inspect, validate and clean the Zippto Night Owl dataset before performing business and financial analysis.

## 2. Dataset Overview

The analysis used the following datasets:

- `orders.csv`
- `customers.csv`
- `stores.csv`
- `riders.csv`
- `experiment_assignment.csv`
- `cost_rider_by_hour.csv`
- `cost_sheet.json`

The original orders dataset contained **340,249 rows**.

## 3. Data Quality Findings

| Check | Result |
|---|---:|
| Raw order rows | 340,249 |
| Exact duplicate rows | 1,127 |
| Repeated order IDs | 3,685 |
| Duplicate order rows removed | 3,685 |
| Test orders excluded | 917 |
| Final cleaned rows | 335,647 |
| Remaining duplicate IDs | 0 |
| Raw UTC-stamped rows | 102,224 |

**Important:** Exact duplicate rows were a subset of the repeated order IDs. The 1,127 exact duplicates were not added again to the 3,685 duplicate rows removed.

## 4. Cleaning Procedures

### 4.1 Duplicate Removal

Repeated order IDs were identified and checked for consistency across order attributes. Duplicate records were removed, retaining one valid record per order ID.

### 4.2 Test Order Removal

Test orders were excluded from business analysis to prevent artificial activity from affecting results.

### 4.3 City Standardization

Inconsistent city names and abbreviations were standardized:

- Bangalore, BLR → Bengaluru
- Bombay → Mumbai
- Gurgaon → Gurugram
- Hyd → Hyderabad

All city values were successfully mapped.

### 4.4 Timestamp Standardization

Two timestamp formats were identified:

- App records contained local IST timestamps.
- Legacy POS records contained UTC timestamps.

UTC timestamps were converted to Asia/Kolkata time. All timestamps were standardized before identifying night orders.

### 4.5 Refund Handling

Refund records were retained separately and linked to their original delivered orders using order IDs.

Refund GMV was already represented as negative values, so it was not inverted again.

## 5. Final Dataset Validation

| Order Status | Cleaned Rows |
|---|---:|
| Delivered | 316,981 |
| Refunded | 10,005 |
| Cancelled | 8,661 |
| **Total** | **335,647** |

Validation confirmed:

- No remaining duplicate order IDs.
- No unmapped city values.
- No missing standardized timestamps.
- Refund records were matched to original delivered orders.

## 6. Conclusion

The dataset was standardized and validated before business analysis. Duplicate records and test orders were excluded, city names were normalized, timestamps were converted to IST, and refunds were handled separately.

The resulting cleaned dataset provides a consistent foundation for the subsequent business performance, unit economics and experiment analyses.
