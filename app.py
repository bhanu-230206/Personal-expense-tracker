
import streamlit as st
import sqlite3
import pandas as pd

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
    date = st.date_input("Expense Date")
    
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
                (str(date), category, description, amount)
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

# Display total
st.subheader("Expense Summary")

if not df.empty:
    total = df["amount"].sum()
    st.metric("Total Expenses", f"₹{total:.2f}")

    # Display expense history
    st.subheader("Expense History")
    st.dataframe(df, use_container_width=True)

    # Category-wise chart
    st.subheader("Category-wise Expenses")
    category_data = df.groupby("category")["amount"].sum()
    st.bar_chart(category_data)

else:
    st.info("No expenses added yet.")

conn.close()