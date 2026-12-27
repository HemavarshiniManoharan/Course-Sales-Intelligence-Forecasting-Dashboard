
import pandas as pd

FILE_PATH = "data/raw/Copy of Outstanding Calls _ NYERAS.xlsx"

df = pd.read_excel(FILE_PATH, sheet_name="Main-Sheet")

columns = [
    "PRICING PITCHED FOR",
    "AMOUNT PAID",
    "Unnamed: 13",
    "Unnamed: 14",
    "Unnamed: 15",
    "Due Date",
    "Comments",
    "Unnamed: 21",
    "Unnamed: 22"
]

print("=" * 90)
print("PAYMENT NOTES INSPECTION")
print("=" * 90)

for col in columns:
    if col not in df.columns:
        continue

    print(f"\n\nCOLUMN: {col}")
    print("-" * 90)

    values = df[col].dropna()

    print("Non-missing values:", len(values))
    print("Unique values:", values.nunique())

    print("\nFirst 15 sample values:")
    for value in values.head(15):
        print(" -", value)

print("\n\nPAYMENT NOTES INSPECTION COMPLETED")
