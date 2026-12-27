import pandas as pd

file_path = "data/raw/Copy of Outstanding Calls _ NYERAS.xlsx"

df = pd.read_excel(file_path, sheet_name="Main-Sheet")

columns = [
    "DOMAIN INTERESED",
    " PRICING PITCHED FOR",
    "AMOUNT PAID",
    "Unnamed: 14",
    "Unnamed: 15",
    "0olk"
]

print("\nPAYMENT COLUMN COMPARISON")
print("=" * 100)

sample = df[columns].head(30)

print(sample.to_string(index=True))

print("\n" + "=" * 100)
print("PAYMENT COLUMN INSPECTION COMPLETED")