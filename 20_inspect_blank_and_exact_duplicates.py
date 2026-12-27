
import pandas as pd

FILE_PATH = "data/raw/Copy of Outstanding Calls _ NYERAS.xlsx"

df = pd.read_excel(FILE_PATH, sheet_name="Main-Sheet")

# 1. Fully blank rows
blank_rows = df[df.isna().all(axis=1)]

print("=" * 70)
print("1. FULLY BLANK ROWS")
print("=" * 70)
print("Count:", len(blank_rows))

# 2. Rows with at least one value
non_empty = df.dropna(how="all")

print("\nNon-empty records:", len(non_empty))

# 3. Exact duplicate non-empty rows
duplicates = non_empty[
    non_empty.duplicated(keep=False)
]

print("\n" + "=" * 70)
print("2. EXACT DUPLICATES AMONG NON-EMPTY ROWS")
print("=" * 70)

print("Rows involved:", len(duplicates))
print("Excess duplicate rows:", non_empty.duplicated().sum())

if not duplicates.empty:
    print(duplicates.to_string(index=False))

# 4. Duplicate groups count
print("\nDuplicate groups:",
      non_empty.duplicated().sum())

print("\nINSPECTION COMPLETED")
