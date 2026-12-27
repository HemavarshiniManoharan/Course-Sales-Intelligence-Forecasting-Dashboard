import pandas as pd

file_path = "data/raw/Copy of Outstanding Calls _ NYERAS.xlsx"

df = pd.read_excel(file_path, sheet_name="Main-Sheet")

course_col = "DOMAIN INTERESED"

print("\nCOURSE DISTRIBUTION")
print("=" * 70)

print("Total records:", len(df))
print("Missing course names:", df[course_col].isna().sum())
print("Unique course labels:", df[course_col].nunique())

print("\nTOP 30 COURSES BY RECORD COUNT")
print("=" * 70)

print(
    df[course_col]
    .value_counts()
    .head(30)
    .to_string()
)

print("\nCOURSE LABELS")
print("=" * 70)

for course in sorted(df[course_col].dropna().unique()):
    print(course)

print("\nCOURSE INSPECTION COMPLETED")