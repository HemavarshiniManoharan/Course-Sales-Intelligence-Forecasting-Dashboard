
import pandas as pd

INPUT_FILE = "data/processed/course_monthly_recorded_payment.csv"
OUTPUT_FILE = "data/processed/complete_top_course_monthly_payment.csv"

payment_df = pd.read_csv(INPUT_FILE)

# Top 5 courses selected from sales forecasting
top_courses = [
    "DATA SCIENCE",
    "WEB DEVELOPMENT (FRONTEND & FULL STACK)",
    "DATA ANALYTICS",
    "ARTIFICIAL INTELLIGENCE",
    "ML/AI"
]

# Keep only complete months: May 2025 to November 2026
month_columns = [
    col for col in payment_df.columns
    if col.startswith(("2025-", "2026-"))
    and col != "2026-12"
]

# Filter top 5 courses
filtered_df = payment_df[
    payment_df["Course"].isin(top_courses)
].copy()

# Keep required columns only
filtered_df = filtered_df[
    ["Course"] + month_columns
].copy()

# Convert payment columns to numeric
for col in month_columns:
    filtered_df[col] = pd.to_numeric(
        filtered_df[col],
        errors="coerce"
    ).fillna(0)

# Recalculate total recorded payment
filtered_df["Total_Recorded_Payment"] = (
    filtered_df[month_columns].sum(axis=1)
)

filtered_df = filtered_df.sort_values("Course")

print("=" * 90)
print("TOP 5 COURSE PAYMENT DATA PREPARATION")
print("=" * 90)

print("\nDataset Shape:")
print(filtered_df.shape)

print("\nMonthly Coverage:")
print(month_columns[0], "to", month_columns[-1])

print("\nCourse-wise Payment Summary:")
print(
    filtered_df[
        ["Course", "Total_Recorded_Payment"]
    ].to_string(index=False)
)

print("\nPrepared Monthly Payment Data:")
print(filtered_df.to_string(index=False))

filtered_df.to_csv(OUTPUT_FILE, index=False)

print("\nSaved to:", OUTPUT_FILE)
print("\nTOP 5 PAYMENT DATA PREPARATION COMPLETED")
