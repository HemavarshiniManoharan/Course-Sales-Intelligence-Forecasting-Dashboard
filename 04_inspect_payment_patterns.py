import pandas as pd

file_path = "data/raw/Copy of Outstanding Calls _ NYERAS.xlsx"

df = pd.read_excel(file_path, sheet_name="Main-Sheet")

columns = [
    "DOMAIN INTERESED",
    " PRICING PITCHED FOR",
    "AMOUNT PAID",
    "Unnamed: 14",
    "Unnamed: 15",
    "0olk",
    "Comments",
    "Unnamed: 21",
    "Unnamed: 22"
]

print("\nPAYMENT STATUS DISTRIBUTION")
print(df["0olk"].value_counts(dropna=False).to_string())

print("\n\nPARTIAL PAYMENT RECORDS")
print("=" * 100)

partial = df[
    df["0olk"].astype(str).str.contains("partial", case=False, na=False)
]

print(partial[columns].head(20).to_string(index=False))

print("\n\nFULL PAYMENT RECORDS")
print("=" * 100)

paid = df[
    df["0olk"].astype(str).str.strip().str.lower().eq("paid")
]

print(paid[columns].head(20).to_string(index=False))

print("\n\nINSPECTION COMPLETED")