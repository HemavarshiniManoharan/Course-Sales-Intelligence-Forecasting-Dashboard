
import pandas as pd

FILE_PATH = "data/raw/Copy of Outstanding Calls _ NYERAS.xlsx"

df = pd.read_excel(FILE_PATH, sheet_name="Main-Sheet")

# Remove unwanted spaces from all column headings
df.columns = df.columns.astype(str).str.strip()

amount_columns = [
    "PRICING PITCHED FOR",
    "AMOUNT PAID",
    "Unnamed: 14",
    "Unnamed: 15"
]

# Convert amount columns to numeric
for col in amount_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Normalize payment status
df["Payment_Status"] = (
    df["0olk"]
    .astype("string")
    .str.strip()
    .str.upper()
)

# Calculate combined amount for inspection only
df["Combined_Amount"] = (
    df["AMOUNT PAID"].fillna(0)
    + df["Unnamed: 14"].fillna(0)
    + df["Unnamed: 15"].fillna(0)
)

df["Difference"] = (
    df["PRICING PITCHED FOR"] - df["Combined_Amount"]
)

print("=" * 90)
print("PAYMENT CONSISTENCY BY STATUS")
print("=" * 90)

summary = df.groupby("Payment_Status", dropna=False).agg(
    Records=("Payment_Status", "size"),
    Pricing_Total=("PRICING PITCHED FOR", "sum"),
    Amount_Paid=("AMOUNT PAID", "sum"),
    Combined_Amount=("Combined_Amount", "sum"),
    Mismatch_Count=(
        "Difference",
        lambda x: (x.abs() > 0.01).sum()
    )
)

print("\nSTATUS-WISE SUMMARY:")
print(summary.to_string())

print("\n\nMISMATCH COUNTS BY STATUS:")

mismatches = df[
    df["PRICING PITCHED FOR"].notna()
    & (df["Difference"].abs() > 0.01)
]

print(
    mismatches.groupby("Payment_Status", dropna=False)
    .size()
    .to_string()
)

print("\n\nPAYMENT CONSISTENCY INSPECTION COMPLETED")
