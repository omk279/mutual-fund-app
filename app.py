import streamlit as st
import pandas as pd

# Load data
df = pd.read_csv("data/cleaned_funds.csv")

# Title
st.title("📊 Mutual Fund Analysis App")
st.markdown("### Analyze Mutual Fund Performance Easily")

# Show dataset
st.subheader("📄 Dataset")
st.dataframe(df)

# Filter by category
st.subheader("🔍 Filter by Category")
category = st.selectbox("Select Category", df["category"].unique())
filtered = df[df["category"] == category]

st.dataframe(filtered)

# Chart
st.subheader("📊 Returns Chart")
st.bar_chart(filtered["returns"])

# Top 5 funds
st.subheader("🏆 Top 5 Funds")
top = df.sort_values(by="returns", ascending=False).head(5)
st.dataframe(top)

# Average return by category
st.subheader("📈 Average Return by Category")
avg = df.groupby("category")["returns"].mean()
st.bar_chart(avg)

# Insights
st.subheader("💡 Insights")
st.write("• Equity funds generally provide higher returns.")
st.write("• Debt funds are more stable with lower risk.")
st.write("• Hybrid funds balance risk and return.")

# Footer
st.markdown("---")
st.markdown("Built using Streamlit, Python, and Data Analysis 🚀")
