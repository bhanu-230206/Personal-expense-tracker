import streamlit as st
import sqlite3
import pandas as pd
from datetime import date

# Connect to database
conn = sqlite3.connect("expenses.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date TEXT,
    category TEXT,
    description TEXT,
    amount REAL
)
""")
conn.commit()

# Application title
st.title("Personal Expense Tracker")
st.write("Manage and track your daily expenses.")

# Input form
with st.form("expense_form"):
    expense_date = st.date_input("Expense Date")

    category = st.selectbox(
        "Category",
        ["Food", "Travel", "Shopping", "Education", "Others"]
    )

    description = st.text_input("Description")

    amount = st.number_input(
        "Amount (₹)",
        min_value=0.0,
        step=10.0
    )

    submitted = st.form_submit_button("Add Expense")

    if submitted:
        if amount > 0:
            cursor.execute(
                """INSERT INTO expenses
                (date, category, description, amount)
                VALUES (?, ?, ?, ?)""",
                (str(expense_date), category, description, amount)
            )
            conn.commit()
            st.success("Expense added successfully!")
        else:
            st.warning("Please enter an amount greater than zero.")

# Fetch expense records
df = pd.read_sql_query(
    "SELECT * FROM expenses ORDER BY date DESC",
    conn
)

# Expense Summary
st.subheader("Expense Summary")

if not df.empty:

    # Today's date and current month
    today = date.today().isoformat()
    current_month = date.today().strftime("%Y-%m")

    # Calculate expenses
    today_total = df[df["date"] == today]["amount"].sum()

    month_total = df[
        df["date"].str.startswith(current_month)
    ]["amount"].sum()

    all_time_total = df["amount"].sum()

    # Display three metrics
    col1, col2, col3 = st.columns(3)

    col1.metric("Today's Expenses", f"₹{today_total:.2f}")
    col2.metric("This Month's Expenses", f"₹{month_total:.2f}")
    col3.metric("All-Time Expenses", f"₹{all_time_total:.2f}")

    # Expense History
    st.subheader("Expense History")
    st.dataframe(df, use_container_width=True)

    # Category-wise chart
    st.subheader("Category-wise Expenses")
    category_data = df.groupby("category")["amount"].sum()
    st.bar_chart(category_data)

else:
    st.info("No expenses added yet.")

conn.close()
