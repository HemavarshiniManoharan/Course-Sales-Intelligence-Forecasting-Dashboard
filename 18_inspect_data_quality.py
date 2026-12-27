
import pandas as pd

file_path = "data/raw/Copy of Outstanding Calls _ NYERAS.xlsx"

df = pd.read_excel(file_path, sheet_name="Main-Sheet")
df.columns = df.columns.astype(str).str.strip()

print("\nDATA QUALITY INSPECTION")
print("=" * 80)

print("Total records:", len(df))

# Check missing values in important columns
important_columns = [
    "DOMAIN INTERESED",
    "PRICING PITCHED FOR",
    "AMOUNT PAID",
    "date of registration",
    "0olk"
]

print("\nMISSING VALUES")
print("-" * 60)

for col in important_columns:
    missing = df[col].isna().sum()
    print(f"{col}: {missing}")

# Check duplicate contact records without displaying personal details
for col in ["PHONE NUMBER", "MAIL I'D OF THE LEAD"]:
    values = df[col].astype("string").str.strip()
    valid_values = values.dropna()
    valid_values = valid_values[valid_values != ""]

    print(f"\nDuplicate {col} values:", valid_values.duplicated().sum())

# Check duplicate phone + course combinations
phone = df["PHONE NUMBER"].astype("string").str.strip()
course = df["DOMAIN INTERESED"].astype("string").str.strip()

valid_pair = (
    phone.notna() & (phone != "") &
    course.notna() & (course != "")
)

duplicate_pairs = df.loc[valid_pair].duplicated(
    subset=["PHONE NUMBER", "DOMAIN INTERESED"]
).sum()

print("\nDuplicate phone + course combinations:", duplicate_pairs)

# Check duplicate complete rows
print("\nExact duplicate rows:", df.duplicated().sum())

# Check negative or zero amounts
price = pd.to_numeric(df["PRICING PITCHED FOR"], errors="coerce")
paid = pd.to_numeric(df["AMOUNT PAID"], errors="coerce")

print("\nAMOUNT VALIDATION")
print("-" * 60)
print("Missing pricing values:", price.isna().sum())
print("Zero or negative pricing:", (price <= 0).sum())
print("Missing amount paid:", paid.isna().sum())
print("Negative amount paid:", (paid < 0).sum())

print("\nDATA QUALITY INSPECTION COMPLETED")
