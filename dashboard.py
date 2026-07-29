import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from streamlit_autorefresh import st_autorefresh


# Page Configuration
st.set_page_config(
    page_title="Fraud Detection Dashboard",
    page_icon="💳",
    layout="wide"
)
st_autorefresh(interval=2000, key="refresh")


st.title("💳 Fraud Detection & Transaction Monitoring Dashboard")

# Load data
df = pd.read_csv("data/fraud_predictions.csv")

# Calculate metrics
total_transactions = len(df)
fraud_transactions = len(df[df["Fraud_Prediction"] == "Fraud"])
normal_transactions = len(df[df["Fraud_Prediction"] == "Normal"])
fraud_percentage = (fraud_transactions / total_transactions) * 100

# Display metrics
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Transactions", total_transactions)
col2.metric("Fraud Transactions", fraud_transactions)
col3.metric("Normal Transactions", normal_transactions)
col4.metric("Fraud %", f"{fraud_percentage:.2f}%")

st.divider()

# Pie Chart
st.subheader("Transaction Distribution")

fig, ax = plt.subplots(figsize=(3, 3))  # Smaller figure

ax.pie(
    [normal_transactions, fraud_transactions],
    labels=["Normal", "Fraud"],
    autopct="%1.1f%%",
    startangle=90,
    radius=0.8,          # Smaller pie
    textprops={"fontsize": 8}  # Smaller text
)

ax.set_aspect("equal")

st.pyplot(fig, use_container_width=False)

# Filter Transactions
st.subheader("Filter Transactions")

choice = st.selectbox(
    "Select Transaction Type",
    ["All", "Fraud", "Normal"]
)

if choice == "All":
    filtered = df
else:
    filtered = df[df["Fraud_Prediction"] == choice]

st.write(f"Showing {len(filtered)} transactions")

st.dataframe(filtered)

# Search Box
st.subheader("Search Transactions")

search = st.text_input("Search any value")

if search:
    result = filtered[
        filtered.astype(str)
        .apply(lambda x: x.str.contains(search, case=False))
        .any(axis=1)
    ]
    st.dataframe(result)

# Download Button
st.download_button(
    label="📥 Download Filtered Data",
    data=filtered.to_csv(index=False),
    file_name="filtered_transactions.csv",
    mime="text/csv"
)
