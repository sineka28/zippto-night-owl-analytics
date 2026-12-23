# M3 – Business Analysis Queries

## 1. Purpose

This document records the Python/Pandas query logic used to calculate the 12 business answers in the Zippto Night Owl Analytics project.

The queries use the prepared DataFrames from the Google Colab analysis notebook.

**Main DataFrames:**
- `orders`: Original raw orders.
- `cleaned_orders`: Final cleaned dataset.
- `financial_orders`: Delivered orders since launch, with corrected financial calculations and allocated store-night costs.
- `experiment`: Customer experiment assignments.

## 2. Q1 – Delivered Orders After Cleaning

```python
q1 = cleaned_orders.loc[
    cleaned_orders["status"] == "DELIVERED",
    "order_id"
].nunique()

print("Delivered orders:", q1)
```

**Result:** 316,981 delivered orders.

## 3. Q2 – Net GMV by City

Refund GMV is already negative, so it is added to gross GMV.

```python
city_gmv = (
    financial_orders.groupby("city_clean")
    .agg(
        gross_gmv=("gmv", "sum"),
        refund_gmv=("refund_gmv", "sum")
    )
    .reset_index()
)

city_gmv["net_gmv"] = (
    city_gmv["gross_gmv"] + city_gmv["refund_gmv"]
)

city_gmv = city_gmv.sort_values(
    "net_gmv", ascending=False
)

print(city_gmv)
```

**Result:** Bengaluru ranked first with net GMV of ₹32,123,771.74.

## 4. Q3 – Night Order Share

```python
night_share = (
    financial_orders["is_night"].mean() * 100
)

print("Night order share:", night_share)
```

**Result:** 16.89%.

## 5. Q4 – Average Order Value

```python
aov = (
    financial_orders.groupby("is_night")["gmv"]
    .mean()
)

print(aov)
```

**Results:**
- Night AOV: ₹475.08
- Day AOV: ₹575.30

## 6. Q5 – On-Time Delivery Percentage

An order is considered on time when delivered minutes are less than or equal to promised minutes.

```python
financial_orders["on_time"] = (
    financial_orders["delivered_minutes"]
    <= financial_orders["promised_minutes"]
)

on_time_rate = (
    financial_orders.groupby("is_night")["on_time"]
    .mean() * 100
)

print(on_time_rate)
```

**Results:**
- Night: 80.31%
- Day: 66.58%

## 7. Q6 – Contribution Margin

The `contribution` column contains revenue after discounts and the applicable rider, packaging and allocated night store costs.

```python
unit_economics = (
    financial_orders.groupby("is_night")
    .agg(
        delivered_orders=("order_id", "nunique"),
        total_contribution=("contribution", "sum")
    )
    .reset_index()
)

unit_economics["contribution_per_order"] = (
    unit_economics["total_contribution"]
    / unit_economics["delivered_orders"]
)

print(unit_economics)
```

**Corrected results:**
- Day contribution per order: ₹94.88
- Night contribution per order: -₹24.36
- Total night contribution: -₹714,893.05

The night store cost allocation was validated against the 896 eligible store-nights.

## 8. Q7 – City With the Lowest Night Contribution

```python
night_orders = financial_orders[
    financial_orders["is_night"] == True
]

night_city = (
    night_orders.groupby("city_clean")
    .agg(
        night_orders=("order_id", "nunique"),
        total_contribution=("contribution", "sum")
    )
    .reset_index()
)

night_city["contribution_per_order"] = (
    night_city["total_contribution"]
    / night_city["night_orders"]
)

night_city = night_city.sort_values(
    "contribution_per_order"
)

print(night_city)
```

**Result:** Hyderabad, at -₹54.67 per night order.

## 9. Q8 – Night Repeat Rate

```python
customer_night_orders = (
    night_orders.groupby("customer_id")["order_id"]
    .nunique()
)

night_repeat_rate = (
    (customer_night_orders >= 2).sum()
    / len(customer_night_orders) * 100
)

print("Night repeat rate:", night_repeat_rate)
```

**Result:** 85.72%.

## 10. Q9 – Refund Rate

Refund GMV is negative in the prepared financial dataset. Absolute refunded GMV is divided by gross GMV.

```python
refund_analysis = (
    financial_orders.groupby("is_night")
    .agg(
        gross_gmv=("gmv", "sum"),
        refund_gmv=("refund_gmv", "sum")
    )
    .reset_index()
)

refund_analysis["refund_rate"] = (
    refund_analysis["refund_gmv"].abs()
    / refund_analysis["gross_gmv"] * 100
)

print(refund_analysis)
```

**Results:**
- Night refund rate: 2.72%
- Day refund rate: 1.81%

## 11. Q10 – Duplicate Order Rows Removed

```python
non_test_orders = orders.loc[
    ~orders["is_test"].astype(bool)
]

duplicate_rows_removed = (
    non_test_orders.duplicated(
        subset=["order_id"]
    ).sum()
)

print(
    "Duplicate order rows removed:",
    duplicate_rows_removed
)
```

**Result:** 3,685 duplicate rows removed.

The 1,127 exact duplicate rows are included within this count.

## 12. Q11 – Raw UTC-Stamped Rows

The legacy POS source records were originally timestamped in UTC.

```python
utc_rows = (
    orders["source_system"]
    .str.lower()
    .eq("legacy_pos")
    .sum()
)

print("Raw UTC-stamped rows:", utc_rows)
```

**Result:** 102,224 rows.

## 13. Q12 – Free-Delivery Experiment

First, calculate night orders per assigned customer, including customers with zero night orders.

```python
night_counts = (
    financial_orders[
        financial_orders["is_night"] == True
    ]
    .groupby("customer_id")["order_id"]
    .nunique()
    .rename("night_orders")
)

experiment_users = (
    experiment[
        ["customer_id", "experiment_group"]
    ]
    .drop_duplicates("customer_id")
)

experiment_user_results = experiment_users.merge(
    night_counts,
    on="customer_id",
    how="left"
)

experiment_user_results["night_orders"] = (
    experiment_user_results["night_orders"].fillna(0)
)
```

Calculate the group-level results:

```python
experiment_summary = (
    experiment_user_results
    .groupby("experiment_group")
    .agg(
        assigned_users=("customer_id", "nunique"),
        night_orders=("night_orders", "sum"),
        users_with_night_orders=(
            "night_orders",
            lambda x: (x > 0).sum()
        ),
        orders_per_assigned_user=(
            "night_orders", "mean"
        ),
        night_conversion=(
            "night_orders",
            lambda x: (x > 0).mean() * 100
        )
    )
    .reset_index()
)

print(experiment_summary)
```

Calculate the relative lift and Welch's t-test:

```python
from scipy.stats import ttest_ind

control = experiment_user_results.loc[
    experiment_user_results["experiment_group"] == "control",
    "night_orders"
]

free = experiment_user_results.loc[
    experiment_user_results["experiment_group"] == "free_delivery",
    "night_orders"
]

relative_lift = (
    (free.mean() - control.mean())
    / control.mean() * 100
)

test_result = ttest_ind(
    free,
    control,
    equal_var=False
)

print("Relative lift:", relative_lift)
print("Mean difference:", free.mean() - control.mean())
print("Welch p-value:", test_result.pvalue)
```

**Results:**
- Control: 0.6501 night orders per assigned user.
- Free delivery: 0.7467 night orders per assigned user.
- Relative lift: 14.85%.
- Mean difference: 0.0966 orders per assigned user.
- Welch's t-test p-value: 1.66 × 10⁻¹⁰.
- 95% confidence interval: 0.067 to 0.126 additional orders per assigned user.

## 14. Conclusion

These queries provide a reproducible record of the business calculations performed for the Zippto Night Owl Analytics challenge.

The final outputs are available in the accompanying business answers, unit economics and experiment reports.

**Important:** These queries rely on the cleaned and prepared DataFrames produced by the project notebook. The financial queries use the corrected store-night allocation results.
