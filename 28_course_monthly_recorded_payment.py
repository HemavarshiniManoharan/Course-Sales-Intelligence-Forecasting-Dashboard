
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

df["AMOUNT PAID"] = pd.to_numeric(
    df["AMOUNT PAID"],
    errors="coerce"
).fillna(0)

# Filter Paid and Paid Partial records
sales = df[
    df["Payment_Status"].isin(["PAID", "PAID PARTIAL"])
    & df["Course"].notna()
    & df["Registration_Date"].notna()
].copy()

# Keep May 2025 to December 2026
sales = sales[
    (sales["Registration_Date"] >= "2025-05-01")
    & (sales["Registration_Date"] < "2027-01-01")
].copy()

sales["Month"] = sales["Registration_Date"].dt.to_period("M").astype(str)

monthly = sales.groupby(
    ["Course", "Month"]
)["AMOUNT PAID"].sum().reset_index()

pivot = monthly.pivot(
    index="Course",
    columns="Month",
    values="AMOUNT PAID"
).fillna(0)

pivot["Total_Recorded_Payment"] = pivot.sum(axis=1)

pivot = pivot.sort_values(
    "Total_Recorded_Payment",
    ascending=False
)

print("=" * 100)
print("COURSE-WISE MONTHLY RECORDED PAYMENT")
print("=" * 100)

print("\nTop 15 Courses:")
print(pivot.head(15).to_string())

output_path = "data/processed/course_monthly_recorded_payment.csv"
pivot.to_csv(output_path)

print("\nSaved to:", output_path)
print("\nMONTHLY RECORDED PAYMENT ANALYSIS COMPLETED")
