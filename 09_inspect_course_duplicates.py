import pandas as pd

file_path = "data/raw/Copy of Outstanding Calls _ NYERAS.xlsx"

df = pd.read_excel(file_path, sheet_name="Main-Sheet")

course_col = "DOMAIN INTERESED"

# Remove leading/trailing spaces and standardize capitalization
df["Course_Normalized"] = (
    df[course_col]
    .astype("string")
    .str.strip()
    .str.upper()
)

# Ignore empty values
df["Course_Normalized"] = df["Course_Normalized"].replace("", pd.NA)

print("\nORIGINAL UNIQUE COURSE LABELS:",
      df[course_col].nunique())

print("NORMALIZED UNIQUE COURSE LABELS:",
      df["Course_Normalized"].nunique())

print("\nCOURSE LABEL MAPPING")
print("=" * 80)

mapping = (
    df.dropna(subset=[course_col])
    .groupby("Course_Normalized")[course_col]
    .agg(lambda x: sorted(x.unique().tolist()))
)

for normalized, original in mapping.items():
    if len(original) > 1:
        print(f"\n{normalized}")
        for name in original:
            print("  -", name)

print("\nCOURSE NORMALIZATION INSPECTION COMPLETED")