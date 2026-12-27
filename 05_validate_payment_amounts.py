import pandas as pd

file_path = "data/raw/Copy of Outstanding Calls _ NYERAS.xlsx"

df = pd.read_excel(file_path, sheet_name="Main-Sheet")

price = pd.to_numeric(df[" PRICING PITCHED FOR"], errors="coerce")
paid = pd.to_numeric(df["AMOUNT PAID"], errors="coerce")
col14 = pd.to_numeric(df["Unnamed: 14"], errors="coerce")
col15 = pd.to_numeric(df["Unnamed: 15"], errors="coerce")

df["Payment_Total"] = paid.fillna(0) + col14.fillna(0) + col15.fillna(0)

df["Difference"] = price - df["Payment_Total"]

print("\nPAYMENT AMOUNT VALIDATION")
print("=" * 70)

print("Total records:", len(df))
print("Records with pricing:", price.notna().sum())
print("Records matching all payment columns:", (df["Difference"] == 0).sum())
print("Records with mismatch:", (df["Difference"] != 0).sum())

print("\nDifference distribution:")
print(df["Difference"].value_counts().head(15))

print("\nSample mismatched records:")
print(
    df.loc[
        df["Difference"] != 0,
        [
            "DOMAIN INTERESED",
            " PRICING PITCHED FOR",
            "AMOUNT PAID",
            "Unnamed: 14",
            "Unnamed: 15",
            "0olk",
            "Difference"
        ]
    ].head(20).to_string(index=False)
)

print("\nVALIDATION COMPLETED")