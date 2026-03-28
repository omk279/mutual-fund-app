import streamlit as st
import pandas as pd
import mysql.connector

# DB connection
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",   # 🔴 change this
    database="fund_db"
)

# Load data
df = pd.read_sql("SELECT * FROM funds", conn)

# UI
st.title("📊 Mutual Fund Analysis App")
st.markdown("### Analyze Fund Performance")

# Show data
st.subheader("Dataset")
st.dataframe(df)

# Filter
category = st.selectbox("Select Category", df["category"].unique())
filtered = df[df["category"] == category]

st.subheader("Filtered Data")
st.dataframe(filtered)

# Chart
st.subheader("Returns Chart")
st.bar_chart(filtered["returns"])

# Top 5
st.subheader("Top 5 Funds")
top = df.sort_values(by="returns", ascending=False).head(5)
st.dataframe(top)

# Avg return
st.subheader("Average Return by Category")
st.bar_chart(df.groupby("category")["returns"].mean())

# Insights
st.subheader("Insights")
st.write("Equity funds give higher returns.")
st.write("Debt funds are more stable.")