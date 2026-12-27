
import pandas as pd

FILE_PATH = "data/raw/Copy of Outstanding Calls _ NYERAS.xlsx"

print("Loading Main-Sheet...")
df = pd.read_excel(FILE_PATH, sheet_name="Main-Sheet")

total_rows = len(df)

print("\n" + "=" * 100)
print("COLUMN COMPLETENESS REPORT")
print("=" * 100)

report = []

for col in df.columns:
    non_missing = df[col].notna().sum()
    missing = df[col].isna().sum()
    unique = df[col].nunique(dropna=True)
    missing_pct = (missing / total_rows) * 100

    report.append({
        "Column": col,
        "Non_Missing": non_missing,
        "Missing": missing,
        "Missing_Percentage": round(missing_pct, 2),
        "Unique_Values": unique
    })

report_df = pd.DataFrame(report)

print(report_df.to_string(index=False))

# Sample values for each column
print("\n" + "=" * 100)
print("COLUMN SAMPLE VALUES")
print("=" * 100)

for col in df.columns:
    print(f"\n{col}")
    samples = df[col].dropna().astype(str).unique()[:5]

    if len(samples) == 0:
        print("No available values")
    else:
        for value in samples:
            print(" -", value)

# Save report for reference
report_df.to_csv(
    "data/processed/column_completeness_report.csv",
    index=False
)

print("\nReport saved to data/processed/column_completeness_report.csv")
print("\nCOLUMN COMPLETENESS INSPECTION COMPLETED")
