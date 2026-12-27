
import pandas as pd

file_path = "data/raw/Copy of Outstanding Calls _ NYERAS.xlsx"

df = pd.read_excel(file_path, sheet_name="Main-Sheet")

# Remove extra spaces from column names
df.columns = df.columns.astype(str).str.strip()

# Convert registration date
df["date of registration"] = pd.to_datetime(
    df["date of registration"],
    errors="coerce"
)

# Convert amount paid
df["AMOUNT PAID"] = pd.to_numeric(
    df["AMOUNT PAID"],
    errors="coerce"
)

# Normalize payment status
df["Payment_Status"] = (
    df["0olk"]
    .astype("string")
    .str.strip()
    .str.upper()
)

# Keep records with valid registration dates
valid_df = df.dropna(subset=["date of registration"]).copy()

# Create month column
valid_df["Month"] = (
    valid_df["date of registration"]
    .dt.to_period("M")
)

# Monthly registration count
monthly_summary = (
    valid_df.groupby("Month")
    .agg(
        Total_Registrations=("date of registration", "size"),
        Recorded_Amount_Paid=("AMOUNT PAID", "sum"),
        Unique_Courses=("DOMAIN INTERESED", "nunique")
    )
)

# Count paid registrations
paid_counts = (
    valid_df[
        valid_df["Payment_Status"].isin(["PAID", "PAID TWICE"])
    ]
    .groupby("Month")
    .size()
    .rename("Paid_Registrations")
)

monthly_summary = monthly_summary.join(
    paid_counts,
    how="left"
)

monthly_summary["Paid_Registrations"] = (
    monthly_summary["Paid_Registrations"].fillna(0).astype(int)
)

print("\nMONTHLY SALES INSPECTION")
print("=" * 90)

print(monthly_summary.to_string())

print("\nTOTAL VALID REGISTRATION DATES:", len(valid_df))
print("INVALID OR MISSING REGISTRATION DATES:", df["date of registration"].isna().sum())

print("\nMONTHLY SALES INSPECTION COMPLETED")
