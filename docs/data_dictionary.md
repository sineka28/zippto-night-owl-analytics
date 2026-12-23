# Zippto Night Owl Analytics
## Data Dictionary – Version 1.0

### 1. Purpose

This document describes the structure, columns and purpose of the datasets provided for the Zippto Night Owl challenge.

It serves as the reference for data cleaning, transformation, business analysis and experiment evaluation.

### 2. Dataset Inventory

| File | Description |
|---|---|
| orders.csv | Main order transaction dataset |
| customers.csv | Customer information |
| stores.csv | Store information and night eligibility |
| riders.csv | Rider information |
| experiment_assignment.csv | Free-delivery experiment assignments |
| cost_sheet.json | Financial cost assumptions |
| cost_rider_by_hour.csv | Rider cost by hour |
| questions.md | Official business questions and definitions |
| README.md | Dataset documentation |

### 3. Orders Dataset

**File:** `orders.csv`

**Purpose:** Contains order transactions, operational details, revenue information and order status.

| Column | Data Type | Description |
|---|---|---|
| order_id | String | Order transaction identifier |
| customer_id | String | Customer identifier |
| store_id | String | Store identifier |
| rider_id | String | Assigned rider identifier |
| city | String | City associated with the order |
| created_at | Timestamp | Order creation timestamp |
| source_system | String | System from which the order originated |
| status | String | Order status |
| gmv | Numeric | Gross merchandise value |
| discount | Numeric | Discount applied to the order |
| delivery_fee | Numeric | Delivery fee charged |
| promo_code | String | Promotional code applied |
| promised_minutes | Integer | Promised delivery duration |
| delivered_minutes | Numeric | Actual delivery duration |
| is_test | Boolean | Indicates whether the record is a test order |

**Observed order statuses:** DELIVERED, CANCELLED and REFUNDED.

### 4. Customers Dataset

**File:** `customers.csv`

**Purpose:** Contains customer-level information.

| Column | Data Type | Description |
|---|---|---|
| customer_id | String | Unique customer identifier |
| city | String | Customer's associated city |
| signup_date | Date | Customer registration date |

### 5. Stores Dataset

**File:** `stores.csv`

**Purpose:** Contains store information and night-operation eligibility.

| Column | Data Type | Description |
|---|---|---|
| store_id | String | Unique store identifier |
| city | String | City in which the store operates |
| night_enabled | Boolean | Indicates whether the store is enabled for night operations |

### 6. Riders Dataset

**File:** `riders.csv`

**Purpose:** Contains rider identification and city information.

| Column | Data Type | Description |
|---|---|---|
| rider_id | String | Unique rider identifier |
| city | String | Rider's associated city |

### 7. Experiment Assignment Dataset

**File:** `experiment_assignment.csv`

**Purpose:** Identifies customers assigned to the free-delivery experiment and control groups.

| Column | Data Type | Description |
|---|---|---|
| customer_id | String | Customer identifier |
| experiment_group | String | Assigned experiment group |
| assigned_at | Date | Date of experiment assignment |

**Observed experiment groups:**
- free_delivery
- control

### 8. Rider Cost Dataset

**File:** `cost_rider_by_hour.csv`

**Purpose:** Provides rider operating costs for each hour of the day.

| Column | Data Type | Description |
|---|---|---|
| hour | Integer | Hour of the day (0–23) |
| rider_cost_per_order | Numeric | Rider operating cost per order in INR |

### 9. Cost Configuration

**File:** `cost_sheet.json`

| Parameter | Value | Description |
|---|---:|---|
| gross_margin_on_goods | 0.22 | Gross margin percentage on goods |
| packaging_cost_per_order | ₹7 | Packaging cost per order |
| night_store_cost_per_store_per_night_inr | ₹2,300 | Night operating cost per eligible store per night |

The provided financial definition is:

Net Revenue = 22% × (GMV − Discount) + Delivery Fee

Night store costs apply to night-enabled stores for every applicable night since launch, including nights with zero orders.

### 10. Important Business Definitions

The following definitions are taken from the official challenge documentation.

| Term | Definition |
|---|---|
| Night | Orders placed between 00:00 and 04:00 IST |
| Day | All other order times |
| Since Launch | Orders placed on or after 28 September 2026, 00:00 IST |
| Delivered Orders | Orders with DELIVERED status after required cleaning |
| Net GMV | GMV minus refunds |
| On-Time Delivery | Delivered within promised minutes |
| Night Repeat Rate | Percentage of eligible night customers with at least two night orders |

### 11. Data Relationships

The expected relationships between datasets are:

- `orders.customer_id` → `customers.customer_id`
- `orders.store_id` → `stores.store_id`
- `orders.rider_id` → `riders.rider_id`
- `customers.customer_id` → `experiment_assignment.customer_id`

These relationships will be validated before performing joins.

### 12. Data Quality Considerations

The dataset documentation identifies the following issues for investigation:

- Duplicate order records.
- Inconsistent city spellings.
- Mixed UTC and IST timestamps.
- Test orders.
- Separate negative refund transaction rows.
- Missing and inconsistent values.

Each issue will be investigated and documented in the data quality audit.

### 13. Documentation Status

**Version:** 1.0  
**Status:** Initial schema documentation  
**Next Update:** After detailed data profiling and validation.

This document will be updated whenever new column-level findings or validated assumptions are identified.
