
import pandas as pd

FILE_PATH = "data/raw/Copy of Outstanding Calls _ NYERAS.xlsx"

df = pd.read_excel(FILE_PATH, sheet_name="Main-Sheet")
df.columns = df.columns.astype(str).str.strip()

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

sales = df[
    df["Payment_Status"].isin(["PAID", "PAID PARTIAL"])
    & df["Registration_Date"].notna()
].copy()

sales = sales[
    (sales["Registration_Date"] >= "2025-05-01")
    & (sales["Registration_Date"] < "2027-01-01")
].copy()

sales["Month"] = sales["Registration_Date"].dt.to_period("M")

monthly = sales.groupby("Month").agg(
    Sales_Records=("Payment_Status", "size"),
    Recorded_Payment=("AMOUNT PAID", "sum"),
    Unique_Courses=("DOMAIN INTERESED", "nunique")
).reset_index()

monthly["Average_Recorded_Payment"] = (
    monthly["Recorded_Payment"] / monthly["Sales_Records"]
)

monthly["Month"] = monthly["Month"].astype(str)

print("=" * 90)
print("OVERALL MONTHLY SALES SUMMARY")
print("=" * 90)

print(monthly.to_string(index=False))

output_path = "data/processed/overall_monthly_sales_summary.csv"
monthly.to_csv(output_path, index=False)

print("\nSaved to:", output_path)
print("\nOVERALL MONTHLY SUMMARY COMPLETED")
