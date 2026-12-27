
import pandas as pd

INPUT_FILE = "data/processed/course_monthly_sales_trend.csv"
OUTPUT_FILE = "data/processed/complete_course_monthly_sales.csv"

df = pd.read_csv(INPUT_FILE)

# Remove December 2026 incomplete month and Total_Sales column
month_columns = [
    col for col in df.columns
    if col != "Course" and col != "Total_Sales"
]

complete_month_columns = [
    col for col in month_columns
    if col < "2026-12"
]

prepared_df = df[["Course"] + complete_month_columns].copy()

# Calculate total sales using complete months only
prepared_df["Total_Sales"] = prepared_df[
    complete_month_columns
].sum(axis=1)

prepared_df.to_csv(OUTPUT_FILE, index=False)

print("=" * 90)
print("COURSE-WISE COMPLETE MONTHLY DATA PREPARATION")
print("=" * 90)

print("\nDataset Shape:", prepared_df.shape)
print("Total Courses:", prepared_df["Course"].nunique())
print("Complete Months:", len(complete_month_columns))

print("\nFirst Month:", complete_month_columns[0])
print("Last Month:", complete_month_columns[-1])

print("\nTop 10 Courses:")
print(
    prepared_df[
        ["Course", "Total_Sales"]
    ]
    .sort_values("Total_Sales", ascending=False)
    .head(10)
    .to_string(index=False)
)

print("\nSaved to:", OUTPUT_FILE)
print("\nCOURSE DATA PREPARATION COMPLETED")
