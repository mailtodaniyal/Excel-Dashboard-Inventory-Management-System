import streamlit as st
import pandas as pd
import numpy as np
import datetime

st.set_page_config(layout="wide")

tabs = st.tabs(["Dashboard", "Daily Sales", "Inventory", "Employee Salaries", "Home Expenses", "Investments"])

if 'sales_data' not in st.session_state:
    st.session_state.sales_data = pd.DataFrame(columns=["Date", "Item", "Quantity", "Unit Price", "Total"])
if 'inventory_data' not in st.session_state:
    st.session_state.inventory_data = pd.DataFrame(columns=["Item", "Category", "Opening Stock", "Purchases", "Sales", "Closing Stock", "Cost Price", "Retail Price"])
if 'employee_data' not in st.session_state:
    st.session_state.employee_data = pd.DataFrame({
        "Name": ["Ali", "Ahmed", "Zara"],
        "Monthly Salary": [30000, 28000, 32000],
        "Attendance Days": [30, 30, 30],
        "Deductions": [0, 0, 0]
    })
if 'home_data' not in st.session_state:
    st.session_state.home_data = pd.DataFrame(columns=["Date", "Item", "Quantity", "Unit Price", "Total"])
if 'investment_data' not in st.session_state:
    st.session_state.investment_data = pd.DataFrame(columns=["Month", "Opening Balance", "Additional Investment", "Total Capital"])

with tabs[1]:
    st.header("Daily Sales")
    with st.form("Add Sale"):
        date = st.date_input("Date", datetime.date.today())
        item = st.text_input("Item Name")
        quantity = st.number_input("Quantity", 0.0)
        unit_price = st.number_input("Unit Price", 0.0)
        submitted = st.form_submit_button("Add Sale")
        if submitted:
            total = quantity * unit_price
            new_row = pd.DataFrame([[date, item, quantity, unit_price, total]], columns=st.session_state.sales_data.columns)
            st.session_state.sales_data = pd.concat([st.session_state.sales_data, new_row], ignore_index=True)
    st.dataframe(st.session_state.sales_data)
    st.metric("Total Sales Today", st.session_state.sales_data[st.session_state.sales_data["Date"] == datetime.date.today()]["Total"].sum())

with tabs[2]:
    st.header("Inventory Management")
    with st.form("Add Inventory Item"):
        item = st.text_input("Item")
        category = st.text_input("Category")
        opening = st.number_input("Opening Stock", 0)
        purchases = st.number_input("Purchases", 0)
        sales = st.number_input("Sales", 0)
        cost_price = st.number_input("Cost Price", 0.0)
        retail_price = st.number_input("Retail Price", 0.0)
        submit_inventory = st.form_submit_button("Add/Update Item")
        if submit_inventory:
            closing = opening + purchases - sales
            new_row = pd.DataFrame([[item, category, opening, purchases, sales, closing, cost_price, retail_price]], columns=st.session_state.inventory_data.columns)
            st.session_state.inventory_data = pd.concat([st.session_state.inventory_data, new_row], ignore_index=True)
    st.dataframe(st.session_state.inventory_data)
    st.metric("Low Stock Items", (st.session_state.inventory_data["Closing Stock"] < 10).sum())

with tabs[3]:
    st.header("Employee Salaries")
    df = st.session_state.employee_data
    df["Net Payout"] = df["Monthly Salary"] - df["Deductions"]
    st.dataframe(df)
    st.metric("Total Salary Expense", df["Net Payout"].sum())

with tabs[4]:
    st.header("Home Expenses")
    with st.form("Add Home Expense"):
        date = st.date_input("Date", datetime.date.today(), key="home_date")
        item = st.text_input("Item Name", key="home_item")
        quantity = st.number_input("Quantity", 0.0, key="home_qty")
        unit_price = st.number_input("Unit Price", 0.0, key="home_price")
        submitted = st.form_submit_button("Add Home Expense")
        if submitted:
            total = quantity * unit_price
            new_row = pd.DataFrame([[date, item, quantity, unit_price, total]], columns=st.session_state.home_data.columns)
            st.session_state.home_data = pd.concat([st.session_state.home_data, new_row], ignore_index=True)
    st.dataframe(st.session_state.home_data)
    st.metric("Total Home Expenses", st.session_state.home_data["Total"].sum())

with tabs[5]:
    st.header("Investments & Opening Balance")
    with st.form("Add Investment"):
        month = st.selectbox("Month", pd.date_range("2023-01-01", periods=24, freq='M').strftime('%B %Y'))
        opening = st.number_input("Opening Balance", 0.0)
        investment = st.number_input("Additional Investment", 0.0)
        submitted = st.form_submit_button("Add Investment")
        if submitted:
            total = opening + investment
            new_row = pd.DataFrame([[month, opening, investment, total]], columns=st.session_state.investment_data.columns)
            st.session_state.investment_data = pd.concat([st.session_state.investment_data, new_row], ignore_index=True)
    st.dataframe(st.session_state.investment_data)
    st.metric("Total Capital", st.session_state.investment_data["Total Capital"].sum())

with tabs[0]:
    st.title("Business Dashboard")
    col1, col2, col3 = st.columns(3)
    col1.metric("Today Sales", st.session_state.sales_data[st.session_state.sales_data["Date"] == datetime.date.today()]["Total"].sum())
    col2.metric("Inventory Items", len(st.session_state.inventory_data))
    col3.metric("Low Stock Count", (st.session_state.inventory_data["Closing Stock"] < 10).sum())
    col4, col5, col6 = st.columns(3)
    col4.metric("Total Salaries", st.session_state.employee_data["Monthly Salary"].sum())
    col5.metric("Home Use Total", st.session_state.home_data["Total"].sum())
    col6.metric("Total Capital", st.session_state.investment_data["Total Capital"].sum())
    st.bar_chart(st.session_state.sales_data.groupby("Date")["Total"].sum())
