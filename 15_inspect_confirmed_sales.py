
import pandas as pd

file_path = "data/raw/Copy of Outstanding Calls _ NYERAS.xlsx"

df = pd.read_excel(file_path, sheet_name="Main-Sheet")

df.columns = df.columns.astype(str).str.strip()

# Normalize payment status
df["Payment_Status"] = (
    df["0olk"]
    .astype("string")
    .str.strip()
    .str.upper()
)

# Convert registration date
df["date of registration"] = pd.to_datetime(
    df["date of registration"],
    errors="coerce"
)

# Convert recorded payment amount
df["AMOUNT PAID"] = pd.to_numeric(
    df["AMOUNT PAID"],
    errors="coerce"
)

# Select Paid and Paid Partial records
sales_df = df[
    df["Payment_Status"].isin(["PAID", "PAID PARTIAL"])
].copy()

# Remove invalid registration dates
sales_df = sales_df.dropna(
    subset=["date of registration"]
)

# Keep only the expected historical period
sales_df = sales_df[
    (sales_df["date of registration"] >= "2025-05-01") &
    (sales_df["date of registration"] <= "2026-12-31")
].copy()

# Create monthly column
sales_df["Month"] = (
    sales_df["date of registration"].dt.to_period("M")
)

# Monthly sales summary
monthly_summary = (
    sales_df.groupby("Month")
    .agg(
        Confirmed_Sales_Records=("Payment_Status", "size"),
        Recorded_Amount_Paid=("AMOUNT PAID", "sum"),
        Unique_Courses=("DOMAIN INTERESED", "nunique")
    )
)

print("\nCONFIRMED SALES INSPECTION")
print("=" * 90)

print(monthly_summary.to_string())

print("\nPAYMENT STATUS BREAKDOWN")
print(sales_df["Payment_Status"].value_counts().to_string())

print("\nTOTAL CONFIRMED SALES RECORDS:", len(sales_df))

print(
    "TOTAL RECORDED AMOUNT PAID:",
    sales_df["AMOUNT PAID"].sum()
)

print("\nINSPECTION COMPLETED")
