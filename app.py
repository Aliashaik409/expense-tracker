import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date
import os

# --------------------------------
# PAGE CONFIG
# --------------------------------

st.set_page_config(
    page_title="Smart Expense Tracker",
    page_icon="💰",
    layout="wide"
)

# --------------------------------
# CUSTOM CSS
# --------------------------------

st.markdown("""
<style>

.main {
    background-color: #0f172a;
}

.block-container {
    padding-top: 1rem;
}

.metric-card {
    background-color: #1e293b;
    padding: 20px;
    border-radius: 15px;
    text-align: center;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------
# CREATE CSV IF NOT EXISTS
# --------------------------------

if not os.path.exists("expenses.csv"):

    pd.DataFrame(
        columns=[
            "Date",
            "Category",
            "Amount",
            "Description"
        ]
    ).to_csv("expenses.csv", index=False)

# --------------------------------
# LOAD DATA
# --------------------------------

df = pd.read_csv("expenses.csv")

# --------------------------------
# HEADER
# --------------------------------

st.title("💰 Smart Expense Tracker")
st.caption("Track and analyze your spending")

# --------------------------------
# SIDEBAR
# --------------------------------

st.sidebar.title("➕ Add Expense")

expense_date = st.sidebar.date_input(
    "Date",
    value=date.today()
)

category = st.sidebar.selectbox(
    "Category",
    [
        "Food",
        "Transport",
        "Shopping",
        "Bills",
        "Entertainment",
        "Education",
        "Travel",
        "Healthcare",
        "Other"
    ]
)

amount = st.sidebar.number_input(
    "Amount",
    min_value=0.0,
    step=10.0
)

description = st.sidebar.text_input(
    "Description"
)

# --------------------------------
# SAVE BUTTON
# --------------------------------

if st.sidebar.button("Save Expense"):

    new_expense = pd.DataFrame({
        "Date": [expense_date],
        "Category": [category],
        "Amount": [amount],
        "Description": [description]
    })

    df = pd.concat(
        [df, new_expense],
        ignore_index=True
    )

    df.to_csv(
        "expenses.csv",
        index=False
    )

    st.success("Expense Saved Successfully")

    st.rerun()

# --------------------------------
# METRICS
# --------------------------------

if len(df) > 0:

    total_expense = df["Amount"].sum()

    highest_expense = df["Amount"].max()

    total_transactions = len(df)

else:

    total_expense = 0
    highest_expense = 0
    total_transactions = 0

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "💸 Total Spending",
        f"₹{total_expense:,.0f}"
    )

with col2:
    st.metric(
        "📊 Transactions",
        total_transactions
    )

with col3:
    st.metric(
        "🔥 Highest Expense",
        f"₹{highest_expense:,.0f}"
    )

st.divider()

# --------------------------------
# TABLE
# --------------------------------

st.subheader("📋 Expense Records")

if len(df) > 0:

    st.dataframe(
        df,
        use_container_width=True
    )

else:

    st.info("No expenses added yet.")

# --------------------------------
# CHARTS
# --------------------------------

if len(df) > 0:

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("🥧 Category Distribution")

        category_summary = (
            df.groupby("Category")["Amount"]
            .sum()
            .reset_index()
        )

        fig = px.pie(
            category_summary,
            names="Category",
            values="Amount",
            hole=0.4
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with col2:

        st.subheader("📈 Spending by Category")

        fig2 = px.bar(
            category_summary,
            x="Category",
            y="Amount"
        )

        st.plotly_chart(
            fig2,
            use_container_width=True
        )

# --------------------------------
# MONTHLY TREND
# --------------------------------

if len(df) > 0:

    st.subheader("📅 Monthly Spending Trend")

    df["Date"] = pd.to_datetime(df["Date"])

    monthly = (
        df.groupby(
            df["Date"].dt.strftime("%Y-%m")
        )["Amount"]
        .sum()
        .reset_index()
    )

    fig3 = px.line(
        monthly,
        x="Date",
        y="Amount",
        markers=True
    )

    st.plotly_chart(
        fig3,
        use_container_width=True
    )

# --------------------------------
# DELETE ALL DATA
# --------------------------------

st.divider()

if st.button("🗑 Clear All Expenses"):

    pd.DataFrame(
        columns=[
            "Date",
            "Category",
            "Amount",
            "Description"
        ]
    ).to_csv(
        "expenses.csv",
        index=False
    )

    st.success("All Expenses Deleted")

    st.rerun()

# --------------------------------
# DOWNLOAD
# --------------------------------

if len(df) > 0:

    st.download_button(
        "⬇ Download Report",
        data=df.to_csv(index=False),
        file_name="expense_report.csv",
        mime="text/csv"
    )