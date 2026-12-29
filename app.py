import calendar

import streamlit as st
from analysis import (
    load_data,
    total_revenue,
    average_order_value,
    revenue_per_product,
    revenue_per_city,
    revenue_per_month,
    units_per_product,
)

st.set_page_config(page_title="Sales Insights Dashboard", layout="wide")
st.title("Sales Insights Dashboard")
st.caption("Made-up sample data, July to December 2026")


@st.cache_data
def get_data():
    return load_data("sales_data_clean.csv")


df = get_data()

st.sidebar.header("Filters")

cities = sorted(df["city"].unique())
products = sorted(df["product"].unique())
months = sorted(df["date"].dt.month.unique())

selected_cities = st.sidebar.multiselect("City", cities, default=cities)
selected_products = st.sidebar.multiselect("Product", products, default=products)
month_range = st.sidebar.select_slider(
    "Months",
    options=months,
    value=(months[0], months[-1]),
    format_func=lambda m: calendar.month_abbr[m],
)

filtered = df[
    df["city"].isin(selected_cities)
    & df["product"].isin(selected_products)
    & df["date"].dt.month.between(month_range[0], month_range[1])
]

if filtered.empty:
    st.warning("No orders match these filters. Choose at least one city and product.")
    st.stop()

col1, col2, col3 = st.columns(3)
col1.metric("Total revenue (Rs)", f"{total_revenue(filtered):,.0f}")
col2.metric("Average order value (Rs)", f"{average_order_value(filtered):,.2f}")
col3.metric("Orders", len(filtered))

st.subheader("Revenue per product")
st.bar_chart(revenue_per_product(filtered))

st.subheader("Revenue per city")
st.bar_chart(revenue_per_city(filtered))

st.subheader("Revenue per month")
st.line_chart(revenue_per_month(filtered))

st.subheader("Units sold per product")
st.bar_chart(units_per_product(filtered))