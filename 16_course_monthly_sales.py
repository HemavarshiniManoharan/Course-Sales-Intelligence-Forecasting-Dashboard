
import pandas as pd

file_path = "data/raw/Copy of Outstanding Calls _ NYERAS.xlsx"

df = pd.read_excel(file_path, sheet_name="Main-Sheet")
df.columns = df.columns.astype(str).str.strip()

# Normalize payment status
df["Payment_Status"] = (
    df["0olk"].astype("string").str.strip().str.upper()
)

# Normalize course names
df["Course"] = (
    df["DOMAIN INTERESED"]
    .astype("string")
    .str.strip()
    .str.upper()
)

# Convert registration date
df["date of registration"] = pd.to_datetime(
    df["date of registration"], errors="coerce"
)

# Select Paid and Paid Partial records
sales_df = df[
    df["Payment_Status"].isin(["PAID", "PAID PARTIAL"])
].copy()

# Keep valid dates and course names
sales_df = sales_df.dropna(
    subset=["date of registration", "Course"]
)

# Keep expected historical period
sales_df = sales_df[
    (sales_df["date of registration"] >= "2025-05-01") &
    (sales_df["date of registration"] < "2027-01-01")
].copy()

# Create monthly period
sales_df["Month"] = (
    sales_df["date of registration"].dt.to_period("M").astype(str)
)

# Identify top 15 courses
top_courses = (
    sales_df["Course"]
    .value_counts()
    .head(15)
    .index
)

top_df = sales_df[sales_df["Course"].isin(top_courses)]

# Course-wise monthly sales count
monthly_course_sales = pd.crosstab(
    top_df["Course"],
    top_df["Month"]
)

print("\nTOP 15 COURSE-WISE MONTHLY SALES")
print("=" * 110)
print(monthly_course_sales.to_string())

print("\nTOTAL SALES RECORDS BY COURSE")
print("=" * 70)

print(
    sales_df["Course"]
    .value_counts()
    .head(15)
    .to_string()
)

print("\nCOURSE-WISE MONTHLY INSPECTION COMPLETED")
