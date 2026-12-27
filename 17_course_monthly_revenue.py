
import pandas as pd

file_path = "data/raw/Copy of Outstanding Calls _ NYERAS.xlsx"

df = pd.read_excel(file_path, sheet_name="Main-Sheet")
df.columns = df.columns.astype(str).str.strip()

# Normalize payment status and course
df["Payment_Status"] = (
    df["0olk"].astype("string").str.strip().str.upper()
)

df["Course"] = (
    df["DOMAIN INTERESED"]
    .astype("string").str.strip().str.upper()
)

# Convert dates and payment amount
df["date of registration"] = pd.to_datetime(
    df["date of registration"], errors="coerce"
)

df["AMOUNT PAID"] = pd.to_numeric(
    df["AMOUNT PAID"], errors="coerce"
)

# Select Paid and Paid Partial records
sales_df = df[
    df["Payment_Status"].isin(["PAID", "PAID PARTIAL"])
].copy()

sales_df = sales_df.dropna(
    subset=["date of registration", "Course"]
)

# Keep expected historical period
sales_df = sales_df[
    (sales_df["date of registration"] >= "2025-05-01") &
    (sales_df["date of registration"] < "2027-01-01")
].copy()

# Create month column
sales_df["Month"] = (
    sales_df["date of registration"].dt.to_period("M").astype(str)
)

# Identify top 15 courses
top_courses = (
    sales_df["Course"].value_counts().head(15).index
)

top_df = sales_df[
    sales_df["Course"].isin(top_courses)
].copy()

# Course-wise monthly recorded payment amount
revenue_summary = pd.pivot_table(
    top_df,
    index="Course",
    columns="Month",
    values="AMOUNT PAID",
    aggfunc="sum",
    fill_value=0
)

print("\nTOP 15 COURSE-WISE MONTHLY RECORDED PAYMENT")
print("=" * 120)

print(revenue_summary.to_string())

print("\nTOTAL RECORDED PAYMENT BY COURSE")
print("=" * 80)

print(
    top_df.groupby("Course")["AMOUNT PAID"]
    .sum()
    .sort_values(ascending=False)
    .to_string()
)

print("\nMONTHLY COURSE REVENUE INSPECTION COMPLETED")
