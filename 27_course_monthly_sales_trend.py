
import pandas as pd

FILE_PATH = "data/raw/Copy of Outstanding Calls _ NYERAS.xlsx"

df = pd.read_excel(FILE_PATH, sheet_name="Main-Sheet")
df.columns = df.columns.astype(str).str.strip()

df["Course"] = (
    df["DOMAIN INTERESED"]
    .astype("string")
    .str.strip()
    .str.upper()
)

df["Payment_Status"] = (
    df["0olk"]
    .astype("string")
    .str.strip()
    .str.upper()
)

df["Registration_Date"] = pd.to_datetime(
    df["date of registration"],
    errors="coerce"
)

# Consider Paid and Paid Partial records
sales = df[
    df["Payment_Status"].isin(["PAID", "PAID PARTIAL"])
    & df["Course"].notna()
    & df["Registration_Date"].notna()
].copy()

# Keep the confirmed analysis period
sales = sales[
    (sales["Registration_Date"] >= "2025-05-01")
    & (sales["Registration_Date"] < "2027-01-01")
].copy()

sales["Month"] = sales["Registration_Date"].dt.to_period("M").astype(str)

monthly = sales.groupby(
    ["Course", "Month"]
).size().reset_index(name="Sales_Count")

pivot = monthly.pivot(
    index="Course",
    columns="Month",
    values="Sales_Count"
).fillna(0).astype(int)

pivot["Total_Sales"] = pivot.sum(axis=1)

pivot = pivot.sort_values(
    "Total_Sales",
    ascending=False
)

print("=" * 100)
print("COURSE-WISE MONTHLY SALES TREND")
print("=" * 100)

print("\nTop 15 Courses:")
print(pivot.head(15).to_string())

output_path = "data/processed/course_monthly_sales_trend.csv"
pivot.to_csv(output_path)

print("\nSaved to:", output_path)
print("\nMONTHLY SALES TREND COMPLETED")
