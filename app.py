import streamlit as st
import pandas as pd
import plotly.express as px
st.title("Sales & Revenue Analysis Dashboard")
df = pd.read_csv("sales_data.csv")
st.subheader("Key Performance Indicators")
col1, col2, col3 = st.columns(3)
col1.metric("Total Sales", f"₹{df['Sales'].sum():,.0f}")
col2.metric("Total Profit", f"₹{df['Profit'].sum():,.0f}")
col3.metric("Total Orders", len(df))
df["Order_Date"] = pd.to_datetime(df["Order_Date"])
sales_trend = df.groupby("Order_Date")["Sales"].sum().reset_index()
fig1 = px.line(
    sales_trend,
    x="Order_Date",
    y="Sales",
    title="Revenue Trend"
)
st.plotly_chart(fig1)
top_products = (
    df.groupby("Product")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)
fig2 = px.bar(
    top_products,
    title="Top 10 Products"
)
st.plotly_chart(fig2)
fig3 = px.pie(
    df,
    names="Category",
    values="Sales",
    title="Sales by Category"
)
st.plotly_chart(fig3)
region_sales = df.groupby("Region")["Sales"].sum().reset_index()
fig4 = px.bar(
    region_sales,
    x="Region",
    y="Sales",
    title="Sales by Region"
)
st.plotly_chart(fig4)