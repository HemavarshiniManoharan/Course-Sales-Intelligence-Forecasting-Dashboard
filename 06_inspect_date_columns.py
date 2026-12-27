import pandas as pd

file_path = "data/raw/Copy of Outstanding Calls _ NYERAS.xlsx"

df = pd.read_excel(file_path, sheet_name="Main-Sheet")

date_columns = ["Timestamp", "date of registration"]

for col in date_columns:
    print("\n" + "=" * 70)
    print("COLUMN:", col)

    dates = pd.to_datetime(df[col], errors="coerce")

    print("Valid dates:", dates.notna().sum())
    print("Missing/Invalid dates:", dates.isna().sum())
    print("Earliest date:", dates.min())
    print("Latest date:", dates.max())

    print("\nSample values:")
    print(df[col].dropna().head(10).to_string(index=False))

print("\n\nDATE INSPECTION COMPLETED")