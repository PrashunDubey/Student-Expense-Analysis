print("Student Expense Analysis Project")
print("python setup successful")
import pandas as pd

df = pd.read_excel("Student_Expense_Management_Dataset.xlsx", sheet_name="Expense_Data")

print(df.head())
print(df.shape)
print(df.columns)
print(df.info())
print(df.columns.tolist())
df = df.iloc[:, :8]

print(df.columns.tolist())
print(df.isnull().sum())
# 1. Check missing values
print("Missing Values:")
print(df.isnull().sum())

# 2. Check duplicate records
print("Duplicate Rows:", df.duplicated().sum())

# 3. Remove duplicate records
df = df.drop_duplicates()

# 4. Check dataset information
print("Dataset Shape:", df.shape)

# 5. Basic expense statistics
print("Total Expense:", df["Amount_INR"].sum())
print("Average Expense:", df["Amount_INR"].mean())
print("Highest Expense:", df["Amount_INR"].max())
print("Lowest Expense:", df["Amount_INR"].min())
# 6. Category-wise expense
print("\nCategory-wise Expense:")
print(df.groupby("Category")["Amount_INR"].sum().sort_values(ascending=False))

# 7. Student-wise expense
print("\nStudent-wise Expense:")
print(df.groupby("Student_Name")["Amount_INR"].sum().sort_values(ascending=False))

# 8. Payment mode analysis
print("\nPayment Mode Analysis:")
print(df.groupby("Payment_Mode")["Amount_INR"].sum().sort_values(ascending=False))
# 9. Monthly Expense Analysis
df["Month"] = df["Date"].dt.to_period("M")

print("\nMonthly Expense:")
print(df.groupby("Month")["Amount_INR"].sum())

# 10. Category-wise Average Expense
print("\nCategory Average Expense:")
print(df.groupby("Category")["Amount_INR"].mean().round(2))

# 11. Top 5 Students by Expense
print("\nTop 5 Students:")
print(
    df.groupby("Student_Name")["Amount_INR"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)
import matplotlib.pyplot as plt

# 1. Monthly Expense Analysis
df["Month"] = df["Date"].dt.to_period("M").astype(str)

monthly_expense = df.groupby("Month")["Amount_INR"].sum()

plt.figure(figsize=(8, 5))
monthly_expense.plot(kind="bar")
plt.title("Monthly Expense Trend")
plt.xlabel("Month")
plt.ylabel("Expense (INR)")
plt.tight_layout()
plt.savefig("monthly_expense.png")
plt.show()


# 2. Category-wise Expense Chart
category_expense = df.groupby("Category")["Amount_INR"].sum().sort_values(ascending=False)

plt.figure(figsize=(9, 5))
category_expense.plot(kind="bar")
plt.title("Expense by Category")
plt.xlabel("Category")
plt.ylabel("Expense (INR)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("category_expense.png")
plt.show()


# 3. Payment Mode Analysis
payment_expense = df.groupby("Payment_Mode")["Amount_INR"].sum()

plt.figure(figsize=(6, 6))
payment_expense.plot(kind="pie", autopct="%1.1f%%")
plt.title("Expense by Payment Mode")
plt.ylabel("")
plt.tight_layout()
plt.savefig("payment_mode_expense.png")
plt.show()


# 4. Top 5 Students
top_students = df.groupby("Student_Name")["Amount_INR"].sum().sort_values(ascending=False).head(5)

plt.figure(figsize=(8, 5))
top_students.plot(kind="bar")
plt.title("Top 5 Students by Expense")
plt.xlabel("Student Name")
plt.ylabel("Expense (INR)")
plt.tight_layout()
plt.savefig("top_students.png")
plt.show()
df.to_csv("cleaned_student_expenses.csv", index=False)

print("All charts and cleaned data saved successfully!")