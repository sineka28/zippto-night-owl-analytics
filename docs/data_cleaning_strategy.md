# Zippto Night Owl Analytics
## Data Cleaning Strategy – Version 1.0

### 1. Purpose

This document defines the data-cleaning methodology for the Zippto Night Owl Analytics project.

The objective is to transform the supplied raw datasets into reliable, consistent and analysis-ready data while preserving the original records and documenting every correction.

All cleaning decisions will be validated using Python and recorded in a reproducible data-quality audit.

### 2. Source Datasets

The cleaning process will use:

- `orders.csv`
- `customers.csv`
- `stores.csv`
- `riders.csv`
- `experiment_assignment.csv`
- `cost_sheet.json`
- `cost_rider_by_hour.csv`

The original ZIP dataset will remain unchanged.

### 3. Data Cleaning Principles

1. Never overwrite the original raw data.
2. Preserve raw values for auditability.
3. Document every cleaning operation.
4. Avoid deleting records without a defined reason.
5. Validate relationships before joining datasets.
6. Reconcile financial records without double-counting refunds.
7. Maintain reproducible transformations.
8. Validate final analytical datasets before calculating business metrics.

### 4. Duplicate Identification and Handling

**Identified issue:**
The raw orders dataset contains repeated order IDs and exact duplicate records.

Initial profiling identified:
- 3,702 order IDs appearing more than once.
- 1,133 exact duplicate rows.

These figures are preliminary profiling results and will be independently reproduced in the audit notebook.

**Cleaning approach:**

1. Identify exact duplicate rows.
2. Identify repeated `order_id` values.
3. Compare associated customer, store, rider, city, status and financial fields.
4. Normalize timestamps before comparing records originating from different systems.
5. Investigate whether repeated records represent the same business transaction.
6. Retain one validated canonical record per genuine order.
7. Flag conflicting records for investigation rather than arbitrarily deleting them.

**Validation:**
- Count exact duplicate rows.
- Count repeated order IDs.
- Count records removed.
- Confirm that the final order-level dataset has unique order identifiers.
- Reconcile all retained and removed records.

### 5. Timestamp Standardization

**Identified issue:**
The dataset contains a mixture of UTC and IST timestamps.

The `source_system` column identifies the originating system.

Initial profiling identified 102,224 timestamp strings ending in `Z`.

**Cleaning approach:**

- Preserve the original `created_at` value.
- Identify UTC timestamps using the source-system and timestamp information.
- Convert UTC timestamps to Asia/Kolkata (IST).
- Interpret unmarked application timestamps according to the dataset documentation as IST.
- Store the standardized timestamp in a separate column.
- Validate the conversion using sample records from both systems.

**Important derived fields:**

- `created_at_raw`
- `created_at_ist`
- `order_date_ist`
- `order_hour_ist`
- `hour_band`
- `is_night`

**Business definition:**

Night orders are orders placed from 00:00 IST up to, but not including, 04:00 IST. Orders at 04:00 IST and later are classified as day orders.

### 6. City Name Standardization

**Identified issue:**
The dataset contains inconsistent spellings and variations of city names.

**Cleaning approach:**

- Identify all unique city values.
- Create a documented city mapping table.
- Standardize known aliases to the four canonical city names.
- Preserve the original city field.
- Validate mappings against the stores and riders datasets.
- Flag unknown or ambiguous values.

**Expected canonical cities:**
- Bengaluru
- Mumbai
- Hyderabad
- Gurugram

### 7. Test Order Handling

**Identified issue:**
Some records are marked as test orders using `is_test`.

Initial profiling identified 917 test records.

**Cleaning approach:**

- Identify records where `is_test = True`.
- Exclude these records from business-performance calculations.
- Preserve them in the raw dataset and audit log.
- Record the number of excluded test records.

**Validation:**
Confirm that no test orders remain in the final analytical order dataset.

### 8. Refund Transaction Handling

**Identified issue:**
Refunds are stored as separate negative transaction rows with status `REFUNDED`.

Their order identifiers use a refund suffix, such as `-R`.

**Cleaning approach:**

1. Identify all refund transaction rows.
2. Extract the corresponding original order identifier.
3. Validate the relationship between refund records and original orders.
4. Preserve negative refund GMV values.
5. Maintain a separate refund transaction dataset.
6. Aggregate refunds against their corresponding original orders for financial reporting.
7. Use the original order's standardized timestamp to classify the refund as night or day.
8. Avoid subtracting the same refund more than once.

**Validation:**
- Count refund transactions.
- Check for unmatched original order identifiers.
- Check duplicate refund identifiers.
- Reconcile total refund GMV.
- Verify refund calculations by city and hour band.

Refund records will not be treated as additional delivered orders.

### 9. Missing Values and Data Consistency

**Identified issue:**
Some records contain missing values, including delivery-duration fields.

Initial profiling identified 18,921 missing `delivered_minutes` values.

**Cleaning approach:**

- Investigate missing values by status.
- Do not automatically replace missing delivery durations with zero.
- Exclude non-delivered orders from delivered-order performance calculations.
- Investigate missing values in delivered orders separately.
- Check numeric fields for invalid or unexpected values.
- Document all exclusions and unresolved issues.

**Validation:**
Produce missing-value summaries before and after cleaning.

### 10. Delivered Order Filtering

For the official business questions, the cleaned order-level analytical dataset will contain valid delivered orders only.

Filtering sequence:

1. Resolve duplicate business transactions.
2. Standardize timestamps.
3. Standardize city names.
4. Exclude test orders.
5. Identify and separate refund transactions.
6. Retain valid `DELIVERED` orders for order-level performance analysis.

Cancelled and refund transaction rows will be preserved separately for audit and reconciliation.

### 11. Data Relationship Validation

Before combining datasets, validate the following relationships:

| Primary Dataset | Related Dataset | Join Key |
|---|---|---|
| Orders | Customers | customer_id |
| Orders | Stores | store_id |
| Orders | Riders | rider_id |
| Customers | Experiment Assignment | customer_id |

Validation checks:

- Unique identifiers in dimension datasets.
- Missing foreign-key matches.
- Duplicate dimension records.
- Unexpected many-to-many joins.
- Row counts before and after joins.

Joins must not unintentionally multiply order records.

### 12. Financial Data Preparation

The provided financial assumptions will be retained as supplied.

**Net revenue definition:**

Net Revenue = 22% × (GMV − Discount) + Delivery Fee

Financial components:

- Goods gross margin: 22%.
- Packaging cost: ₹7 per order.
- Night store operating cost: ₹2,300 per eligible store per night.
- Rider costs: Based on the supplied hourly cost file.

**Night store cost allocation:**

- Identify night-enabled stores.
- Generate the applicable store-night combinations since launch.
- Include every applicable night, even when a store has zero orders.
- Calculate store-night operating expenses separately.
- Allocate costs across orders for store-nights with orders.
- Retain zero-order store-night expenses in total night operating costs.

Refunds will be incorporated according to the official financial definitions, with explicit reconciliation to prevent double-counting.

### 13. Business Date and Time Filtering

Official challenge definitions:

| Definition | Rule |
|---|---|
| Night | 00:00–03:59 IST |
| Day | All remaining hours |
| Launch date | 28 September 2026 |
| Since launch | On or after 28 September 2026, 00:00 IST |

All business date and time filters will use standardized IST timestamps.

### 14. Experiment Data Preparation

The experiment assignment dataset will be validated before evaluating the free-delivery experiment.

Checks:

- Unique customer assignment.
- Valid experiment group labels.
- Customer ID matching.
- Assignment date validation.
- Group-size comparison.
- Randomisation balance checks.

The primary experiment metric will use:

Night Orders per Assigned User = Total Eligible Night Orders / Total Assigned Users in the Group

The free-delivery and control groups will be compared using percentage lift and appropriate statistical methods.

All assigned users will remain in the relevant denominator, including users with zero night orders.

### 15. Data Quality Audit Metrics

The first audit notebook will record:

| Audit Metric | Purpose |
|---|---|
| Raw row count | Establish original dataset size |
| Exact duplicate rows | Identify exact copies |
| Repeated order IDs | Identify repeated business transactions |
| Duplicate rows removed | Measure deduplication |
| Test records | Measure excluded test data |
| UTC timestamp records | Validate timezone issue |
| City spelling variations | Measure standardization |
| Refund transactions | Reconcile negative financial records |
| Missing values | Assess completeness |
| Delivered orders | Establish final order population |
| Unmatched dimension keys | Validate relationships |

Every audit metric will include its calculation and validation method.

### 16. Expected Outputs

The cleaning workflow will produce:

- A cleaned order-level dataset.
- A separate refund transaction dataset.
- A standardized city mapping.
- Standardized IST timestamps.
- A data-quality audit summary.
- A documented cleaning log.
- Validation checks for dataset relationships.

### 17. Documentation and Version Control

**Document:** Data Cleaning Strategy  
**Version:** 1.0  
**Status:** Initial strategy defined  
**Next Review:** After implementation and data-quality validation.

Any changes to the cleaning methodology will be documented with the reason, affected records and impact on analytical results.

---

**Principle:** Every transformation must be explainable, reproducible and supported by evidence from the source dataset.
