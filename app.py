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

df = load_data("sales_data_clean.csv")

col1, col2, col3 = st.columns(3)
col1.metric("Total revenue (Rs)", f"{total_revenue(df):,.0f}")
col2.metric("Average order value (Rs)", f"{average_order_value(df):,.2f}")
col3.metric("Orders", len(df))

st.subheader("Revenue per product")
st.bar_chart(revenue_per_product(df))

st.subheader("Revenue per city")
st.bar_chart(revenue_per_city(df))

st.subheader("Revenue per month")
st.line_chart(revenue_per_month(df))

st.subheader("Units sold per product")
st.bar_chart(units_per_product(df))