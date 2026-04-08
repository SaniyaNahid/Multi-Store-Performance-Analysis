import streamlit as st
import pandas as pd
from src.analysis import load_data, total_sales_by_store, average_sales, best_store, sales_trend

st.title("📊 Multi-Store Sales Analysis Dashboard")

file_path = "data/sales_data.csv"

df = load_data(file_path)

st.subheader("Raw Data")
st.write(df)

st.subheader("Total Sales by Store")
st.bar_chart(total_sales_by_store(df))

st.subheader("Average Sales")
st.write(average_sales(df))

store, sales = best_store(df)
st.subheader("Best Performing Store")
st.write(f"{store} with {sales} sales")

st.subheader("Sales Trend Over Time")
st.line_chart(sales_trend(df))