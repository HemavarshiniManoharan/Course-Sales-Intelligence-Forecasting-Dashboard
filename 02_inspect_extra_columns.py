import pandas as pd
from pathlib import Path

file_path = Path("data/raw/Copy of Outstanding Calls _ NYERAS.xlsx")

df = pd.read_excel(file_path, sheet_name="Main-Sheet")

print("=" * 60)
print("EXTRA COLUMN INSPECTION")
print("=" * 60)

# Inspect columns from Unnamed: 12 onwards
extra_columns = df.columns[12:]

for col in extra_columns:
    print("\n" + "-" * 50)
    print(f"Column: {col}")
    print(f"Data type: {df[col].dtype}")
    print(f"Non-empty records: {df[col].notna().sum()}")
    print(f"Missing records: {df[col].isna().sum()}")
    print("Sample values:")

    values = df[col].dropna().astype(str).unique()[:15]

    for value in values:
        print(" -", value)

print("\n" + "=" * 60)
print("INSPECTION COMPLETED")
print("=" * 60)