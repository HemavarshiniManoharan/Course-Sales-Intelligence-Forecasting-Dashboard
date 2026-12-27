
import pandas as pd

file_path = "data/raw/Copy of Outstanding Calls _ NYERAS.xlsx"

# Read Excel file
df = pd.read_excel(file_path, sheet_name="Main-Sheet")

# Remove extra spaces from column names
df.columns = df.columns.astype(str).str.strip()

print("\nACTUAL COLUMN NAMES")
print("=" * 80)

for index, column in enumerate(df.columns):
    print(index, repr(column))

# Identify required columns
required_columns = [
    "DOMAIN INTERESED",
    "PRICING PITCHED FOR",
    "AMOUNT PAID",
    "Unnamed: 14",
    "Unnamed: 15"
]

missing_columns = [
    col for col in required_columns if col not in df.columns
]

if missing_columns:
    print("\nMissing columns:", missing_columns)
    print("\nPlease check the actual column names above.")
    raise SystemExit

# Normalize course names
df["Course_Normalized"] = (
    df["DOMAIN INTERESED"]
    .astype("string")
    .str.strip()
    .str.upper()
)

# Convert payment columns to numeric
amount_columns = [
    "PRICING PITCHED FOR",
    "AMOUNT PAID",
    "Unnamed: 14",
    "Unnamed: 15"
]

for col in amount_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Course-wise summary
summary = (
    df.dropna(subset=["Course_Normalized"])
    .groupby("Course_Normalized")
    .agg(
        Total_Records=("Course_Normalized", "size"),
        Total_Pricing_Pitched=("PRICING PITCHED FOR", "sum"),
        Amount_Paid=("AMOUNT PAID", "sum"),
        Unnamed_14_Total=("Unnamed: 14", "sum"),
        Unnamed_15_Total=("Unnamed: 15", "sum"),
        Average_Pricing=("PRICING PITCHED FOR", "mean")
    )
)

summary["Combined_Amount_Columns"] = (
    summary["Amount_Paid"]
    + summary["Unnamed_14_Total"]
    + summary["Unnamed_15_Total"]
)

summary = summary.sort_values(
    by="Amount_Paid",
    ascending=False
)

print("\nCOURSE-WISE PAYMENT AMOUNT INSPECTION")
print("=" * 110)

print(summary.round(2).to_string())

print("\nINSPECTION COMPLETED")
