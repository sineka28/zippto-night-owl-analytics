
import streamlit as st
import pandas as pd
import plotly.express as px

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------
st.set_page_config(
    page_title="Zippto Night Owl Analytics",
    page_icon="🌙",
    layout="wide"
)

# --------------------------------------------------
# VALIDATED PROJECT DATA
# --------------------------------------------------

# Overall order performance
overall = {
    "cleaned_delivered_orders": 316981,
    "since_launch_day_orders": 144383,
    "since_launch_night_orders": 29343,
    "night_share": 16.890391
}

# Day vs night metrics
performance = pd.DataFrame({
    "Period": ["Day", "Night"],
    "Delivered Orders": [144383, 29343],
    "AOV": [575.300771, 475.075972],
    "On-Time Delivery (%)": [66.584016, 80.312170],
    "Contribution per Order": [94.88, -24.36],
    "Refund Rate (%)": [1.810398, 2.718752]
})

# City-level net GMV
city_gmv = pd.DataFrame({
    "City": [
        "Bengaluru", "Mumbai", "Gurugram", "Hyderabad"
    ],
    "Net GMV": [
        32123771.74,
        29164027.49,
        17017372.66,
        16815852.52
    ]
})

# Night city contribution
city_night = pd.DataFrame({
    "City": [
        "Bengaluru", "Mumbai", "Gurugram", "Hyderabad"
    ],
    "Night Orders": [10070, 8973, 5239, 5061],
    "Contribution per Order": [
        -4.69, -12.34, -53.49, -54.67
    ]
})

# Experiment summary
experiment = pd.DataFrame({
    "Group": ["Control", "Free Delivery"],
    "Assigned Users": [20902, 21098],
    "Users with Night Orders": [4426, 4542],
    "Night Orders": [13589, 15754],
    "Night Orders per User": [0.650129, 0.746706],
    "Night Conversion (%)": [21.175007, 21.528107],
    "Day Orders per User": [3.421299, 3.453929],
    "Night AOV": [474.542722, 475.535941],
    "Day AOV": [574.034655, 576.543275],
    "Contribution per User": [316.413768, 301.967387],
    "Night Contribution per User": [-7.262041, -26.689822],
    "Night Contribution per Order": [-11.170151, -35.743422]
})

# Statistical results
experiment_lift = 14.854998
mean_difference = 0.09657667
p_value = 1.660975e-10
ci_lower = 0.06696002
ci_upper = 0.1261933
randomization_p = 0.492489478

# Weekly experiment lift
weekly = pd.DataFrame({
    "Week": [
        "Sep 28", "Oct 05", "Oct 12", "Oct 19",
        "Oct 26", "Nov 02", "Nov 09", "Nov 16"
    ],
    "Relative Lift (%)": [
        36.5735, 27.1882, 12.0466, 14.4234,
        10.1906, 12.5093, 7.4668, -0.0289
    ]
})

# Night store cost audit
store_audit = {
    "night_enabled_stores": 16,
    "calendar_nights": 56,
    "eligible_store_nights": 896,
    "fixed_store_cost": 2060800,
    "zero_order_store_nights": 0
}

# --------------------------------------------------
# HEADER
# --------------------------------------------------
st.title("🌙 Zippto Night Owl Analytics")

st.markdown(
    "**Evaluating Late-Night Delivery Profitability, "
    "Customer Behaviour and Business Growth**"
)

st.caption(
    "India AI Open 2026 | Data Analyst Track | "
    "Analysis period: 28 September – 22 November 2026"
)

st.divider()

# --------------------------------------------------
# SIDEBAR FILTER
# --------------------------------------------------
st.sidebar.title("Dashboard Filters")

all_cities = [
    "Bengaluru", "Mumbai", "Gurugram", "Hyderabad"
]

selected_cities = st.sidebar.multiselect(
    "Select cities",
    all_cities,
    default=all_cities
)

if not selected_cities:
    st.warning("Please select at least one city.")
    st.stop()

filtered_gmv = city_gmv[
    city_gmv["City"].isin(selected_cities)
]

filtered_night = city_night[
    city_night["City"].isin(selected_cities)
]

st.sidebar.info(
    "City filters apply to the city-level charts. "
    "Overall and experiment metrics use all four cities."
)

# --------------------------------------------------
# KPI CARDS
# --------------------------------------------------
st.subheader("Key Performance Indicators")

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Cleaned Delivered Orders",
    f"{overall['cleaned_delivered_orders']:,}"
)

c2.metric(
    "Night Order Share",
    f"{overall['night_share']:.2f}%"
)

c3.metric(
    "Night Contribution / Order",
    "₹-24.36",
    delta="-₹24.36",
    delta_color="inverse"
)

c4.metric(
    "Free Delivery Order Lift",
    f"+{experiment_lift:.2f}%"
)

st.caption(
    "The cleaned delivered-order count covers the full "
    "16-week dataset. Other operational comparisons "
    "shown below cover the since-launch period."
)

st.divider()

# --------------------------------------------------
# TABS
# --------------------------------------------------
tab1, tab2, tab3, tab4 = st.tabs([
    "Overview",
    "City Analysis",
    "Experiment Analysis",
    "Operational Costs"
])

# --------------------------------------------------
# TAB 1: OVERVIEW
# --------------------------------------------------
with tab1:

    st.subheader("Day vs Night Performance")

    st.dataframe(
        performance.style.format({
            "AOV": "₹{:,.2f}",
            "On-Time Delivery (%)": "{:.2f}%",
            "Contribution per Order": "₹{:,.2f}",
            "Refund Rate (%)": "{:.2f}%"
        }),
        use_container_width=True,
        hide_index=True
    )

    col1, col2 = st.columns(2)

    with col1:
        fig = px.bar(
            performance,
            x="Period",
            y="Delivered Orders",
            color="Period",
            title="Delivered Orders: Day vs Night",
            text_auto=",.0f"
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        fig = px.bar(
            performance,
            x="Period",
            y="AOV",
            color="Period",
            title="Average Order Value",
            text_auto=".2f"
        )
        st.plotly_chart(fig, use_container_width=True)

    st.subheader("Contribution Comparison")

    fig = px.bar(
        performance,
        x="Period",
        y="Contribution per Order",
        color="Period",
        title="Contribution per Delivered Order",
        text_auto=".2f"
    )

    fig.add_hline(y=0, line_dash="dash")
    st.plotly_chart(fig, use_container_width=True)

    st.info(
        "Night operations generated negative contribution "
        "of ₹24.36 per order, compared with positive daytime "
        "contribution of ₹94.88 per order."
    )

# --------------------------------------------------
# TAB 2: CITY ANALYSIS
# --------------------------------------------------
with tab2:

    st.subheader("Net GMV by City")

    fig = px.bar(
        filtered_gmv.sort_values("Net GMV", ascending=False),
        x="City",
        y="Net GMV",
        color="City",
        title="Net GMV Since Launch",
        text_auto=",.0f"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Night Profitability by City")

    fig = px.bar(
        filtered_night.sort_values(
            "Contribution per Order"
        ),
        x="City",
        y="Contribution per Order",
        color="City",
        title="Night Contribution per Order",
        text_auto=".2f"
    )

    fig.add_hline(y=0, line_dash="dash")
    st.plotly_chart(fig, use_container_width=True)

    st.dataframe(
        filtered_night,
        use_container_width=True,
        hide_index=True
    )

    st.warning(
        "Hyderabad has the most negative night contribution "
        "per order at ₹-54.67."
    )

# --------------------------------------------------
# TAB 3: EXPERIMENT ANALYSIS
# --------------------------------------------------
with tab3:

    st.subheader("Free-Delivery Experiment")

    a, b, c = st.columns(3)

    a.metric(
        "Relative Lift",
        f"+{experiment_lift:.2f}%"
    )

    b.metric(
        "Statistical p-value",
        f"{p_value:.2e}"
    )

    c.metric(
        "City Balance p-value",
        f"{randomization_p:.4f}"
    )

    st.subheader("Group Comparison")

    st.dataframe(
        experiment.style.format({
            "Night Orders per User": "{:.4f}",
            "Night Conversion (%)": "{:.2f}%",
            "Day Orders per User": "{:.4f}",
            "Night AOV": "₹{:.2f}",
            "Day AOV": "₹{:.2f}",
            "Contribution per User": "₹{:.2f}",
            "Night Contribution per User": "₹{:.2f}",
            "Night Contribution per Order": "₹{:.2f}"
        }),
        use_container_width=True,
        hide_index=True
    )

    fig = px.bar(
        experiment,
        x="Group",
        y="Night Orders per User",
        color="Group",
        title="Night Orders per Assigned User",
        text_auto=".4f"
    )

    st.plotly_chart(fig, use_container_width=True)

    fig = px.bar(
        experiment,
        x="Group",
        y="Contribution per User",
        color="Group",
        title="Total Contribution per Assigned User",
        text_auto=".2f"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Weekly Promotional Lift")

    fig = px.line(
        weekly,
        x="Week",
        y="Relative Lift (%)",
        markers=True,
        title="Weekly Free-Delivery Lift"
    )

    fig.add_hline(y=0, line_dash="dash")
    st.plotly_chart(fig, use_container_width=True)

    st.write(
        f"Mean difference: {mean_difference:.6f} "
        "night orders per assigned user"
    )

    st.write(
        f"95% confidence interval: "
        f"{ci_lower:.5f} to {ci_upper:.5f}"
    )

    st.warning(
        "Free delivery increased order frequency, but the "
        "free-delivery group had lower observed contribution "
        "per assigned user. Weekly lift approached zero "
        "in the final observed week."
    )

# --------------------------------------------------
# TAB 4: OPERATIONAL COSTS
# --------------------------------------------------
with tab4:

    st.subheader("Night Store Cost Allocation Audit")

    a, b, c = st.columns(3)

    a.metric(
        "Night-Enabled Stores",
        store_audit["night_enabled_stores"]
    )

    b.metric(
        "Eligible Store-Nights",
        f"{store_audit['eligible_store_nights']:,}"
    )

    c.metric(
        "Zero-Order Store-Nights",
        store_audit["zero_order_store_nights"]
    )

    st.metric(
        "Total Night Store Cost",
        f"₹{store_audit['fixed_store_cost']:,.0f}"
    )

    st.write(
        "Fixed store costs were allocated at the "
        "individual store-night level."
    )

    st.success(
        "Validation passed: allocated cost equals the expected "
        "fixed cost of ₹2,060,800."
    )

# --------------------------------------------------
# FOOTER
# --------------------------------------------------
st.divider()

st.caption(
    "Zippto Night Owl Analytics | India AI Open 2026 | "
    "All dashboard figures are based on validated project "
    "analysis outputs. Summary-level visualisation."
)

st.caption(
    "Prepared as a business decision-support dashboard. "
    "Contribution and experiment findings should be "
    "interpreted with the documented analytical limitations."
)
