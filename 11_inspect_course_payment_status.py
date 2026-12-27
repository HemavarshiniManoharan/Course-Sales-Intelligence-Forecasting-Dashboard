import pandas as pd

file_path = "data/raw/Copy of Outstanding Calls _ NYERAS.xlsx"

df = pd.read_excel(file_path, sheet_name="Main-Sheet")

df["Course_Normalized"] = (
    df["DOMAIN INTERESED"]
    .astype("string")
    .str.strip()
    .str.upper()
)

df["Payment_Status_Normalized"] = (
    df["0olk"]
    .astype("string")
    .str.strip()
    .str.upper()
)

print("\nCOURSE-WISE PAYMENT STATUS")
print("=" * 90)

summary = pd.crosstab(
    df["Course_Normalized"],
    df["Payment_Status_Normalized"],
    margins=True
)

print(summary.to_string())

print("\nCOURSE PAYMENT SUMMARY COMPLETED")