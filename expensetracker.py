import pandas as pd
import streamlit as st

st.title("Expense Tracker")

if "expenses" not in st.session_state:
    st.session_state.expenses = []

st.header("Add New Expense")

description = st.text_input("Description")
amount = st.number_input("Amount (₹)", min_value=0.0, format="%.2f")
category = st.selectbox(
    "Category", ["food", "transport", "entertainment", "other"]
)
date = st.date_input("Date")

if st.button("Add Expense"):
    st.session_state.expenses.append(
        {
            "Date": date,
            "Description": description,
            "Category": category,
            "Amount": amount,
        }
    )
    st.success("Expense added!")

if st.session_state.expenses:
    df = pd.DataFrame(st.session_state.expenses)
    st.subheader("Expenses")
    st.dataframe(df, use_container_width=True)
    st.write(f"**Total:** ₹{df['Amount'].sum():.2f}")

    st.subheader("Spending by Category")
    category_totals = df.groupby("Category")["Amount"].sum()
    st.bar_chart(category_totals)
