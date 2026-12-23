import streamlit as st
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="Student Expense Dashboard",
    page_icon="💰",
    layout="wide"
)

# Load dataset
df = pd.read_csv("cleaned_student_expenses.csv")

df["Date"] = pd.to_datetime(df["Date"])
df["Amount_INR"] = pd.to_numeric(df["Amount_INR"])

# Dashboard title
st.title("🎓 Student Expense Analysis Dashboard")
st.write("Analyze and monitor student spending patterns.")

# Sidebar
st.sidebar.header("Dashboard Filters")

students = ["All Students"] + sorted(
    df["Student_Name"].dropna().unique().tolist()
)

selected_student = st.sidebar.selectbox(
    "Select Student",
    students
)

# Filter data
if selected_student == "All Students":
    filtered_df = df.copy()
else:
    filtered_df = df[
        df["Student_Name"] == selected_student
    ].copy()

# Metrics
st.subheader("Expense Overview")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Expense",
    f"₹{filtered_df['Amount_INR'].sum():,.0f}"
)

col2.metric(
    "Total Transactions",
    len(filtered_df)
)

col3.metric(
    "Average Expense",
    f"₹{filtered_df['Amount_INR'].mean():,.0f}"
    if len(filtered_df) > 0 else "₹0"
)

st.divider()

# Category analysis
st.subheader("Category-wise Expenses")

category_data = filtered_df.groupby(
    "Category"
)["Amount_INR"].sum()

st.bar_chart(category_data)

# Monthly analysis
st.subheader("Monthly Expenses")

monthly_data = filtered_df.groupby(
    "Month"
)["Amount_INR"].sum().sort_index()

st.line_chart(monthly_data)

# Payment mode analysis
st.subheader("Payment Mode Analysis")

payment_data = filtered_df.groupby(
    "Payment_Mode"
)["Amount_INR"].sum()

st.bar_chart(payment_data)

# Transaction details
st.subheader("Transaction Details")

st.dataframe(
    filtered_df,
    use_container_width=True
)

st.success("Student Expense Dashboard Loaded Successfully!")