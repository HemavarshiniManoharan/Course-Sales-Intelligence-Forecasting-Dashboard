
import pandas as pd
import re

INPUT_FILE = "data/processed/course_monthly_recorded_payment.csv"

df = pd.read_csv(INPUT_FILE)

print("=" * 90)
print("COURSE-WISE PAYMENT FORECASTING READINESS")
print("=" * 90)

print("\n1. Dataset Shape:")
print(df.shape)

print("\n2. Column Names:")
print(df.columns.tolist())

# Identify monthly columns
month_columns = [
    col for col in df.columns
    if re.fullmatch(r"\d{4}-\d{2}", str(col))
]

print("\n3. Monthly Columns:")
print(month_columns)

if not month_columns:
    print("\nNo monthly columns found. Please check the dataset structure.")
    raise SystemExit

# Convert monthly values to numeric
for col in month_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

print("\n4. Date Coverage:")
print("First month:", month_columns[0])
print("Last month:", month_columns[-1])
print("Total months:", len(month_columns))

print("\n5. Missing Values:")
print(df[month_columns].isnull().sum().to_string())

print("\n6. Top 5 Sales Forecast Courses - Payment Data Availability:")

top_courses = [
    "DATA SCIENCE",
    "WEB DEVELOPMENT (FRONTEND & FULL STACK)",
    "DATA ANALYTICS",
    "ARTIFICIAL INTELLIGENCE",
    "ML/AI"
]

df["Course_Normalized"] = (
    df["Course"].astype(str).str.strip().str.upper()
)

for course in top_courses:

    matching = df[
        df["Course_Normalized"] == course
    ]

    if matching.empty:
        print(f"\n{course}: NOT FOUND")
        continue

    values = matching[month_columns].sum(axis=0)

    print(f"\n{course}")
    print("Total recorded payment:", values.sum())
    print("Months with payment:", (values > 0).sum())
    print("Monthly recorded payment:")
    print(values.to_string())

print("\nPAYMENT FORECASTING READINESS INSPECTION COMPLETED")
