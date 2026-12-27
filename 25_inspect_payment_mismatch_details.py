
import pandas as pd

FILE_PATH = "data/raw/Copy of Outstanding Calls _ NYERAS.xlsx"

df = pd.read_excel(FILE_PATH, sheet_name="Main-Sheet")
df.columns = df.columns.astype(str).str.strip()

amount_columns = [
    "PRICING PITCHED FOR",
    "AMOUNT PAID",
    "Unnamed: 14",
    "Unnamed: 15"
]

for col in amount_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df["Combined_Amount"] = (
    df["AMOUNT PAID"].fillna(0)
    + df["Unnamed: 14"].fillna(0)
    + df["Unnamed: 15"].fillna(0)
)

df["Difference"] = (
    df["PRICING PITCHED FOR"] - df["Combined_Amount"]
)

mismatches = df[
    df["PRICING PITCHED FOR"].notna()
    & (df["Difference"].abs() > 0.01)
]

columns_to_show = [
    "DOMAIN INTERESED",
    "PRICING PITCHED FOR",
    "AMOUNT PAID",
    "Unnamed: 14",
    "Unnamed: 15",
    "0olk",
    "Difference"
]

print("=" * 90)
print("PAYMENT MISMATCH DETAILS")
print("=" * 90)

print(mismatches[columns_to_show].to_string(index=False))

print("\nTotal mismatch records:", len(mismatches))
