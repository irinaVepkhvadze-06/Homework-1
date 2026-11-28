import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Budget App", 
)
st.title("Personal Budget Tracker")
st.caption("Track your daily expenses easily")

if "expenses" not in st.session_state:
    st.session_state.expenses = []

category_list = ["Food", "Transport", "Grocery", "Health Care", "Fuel", "Other"]

expenses_name = st.sidebar.text_input("Expense Name")
amount = st.sidebar.number_input("Amount", min_value=0.00)
chosen_category = st.sidebar.selectbox("Select category", category_list)
date = st.sidebar.date_input("Select Date")


if st.sidebar.button("Submit"):
    st.session_state.expenses.append({
        "Name": expenses_name,
        "Amount": amount,
        "Category": str(chosen_category),
        "Date": str(date),
    })

selected_category = st.selectbox("Filter", ["All"] + category_list, key="filter_category")

shown_expenses = []
for item in st.session_state.expenses:
    if selected_category == "All" or item["Category"] == selected_category:
        shown_expenses.append(item)

total = 0
for item in st.session_state.expenses:
    total += item["Amount"]

st.metric("Total Expenses", total)

if st.button("Clear All"):
    st.session_state.expenses = []

df = pd.DataFrame(shown_expenses)
st.dataframe(df)

