
import pandas as pd

FILE_PATH = "data/processed/overall_monthly_sales_summary.csv"

df = pd.read_csv(FILE_PATH)

print("=" * 90)
print("MONTHLY FORECASTING DATA VALIDATION")
print("=" * 90)

print("\n1. Dataset Shape:")
print(df.shape)

print("\n2. Column Names:")
print(df.columns.tolist())

print("\n3. Missing Values:")
print(df.isnull().sum())

print("\n4. Duplicate Month Records:")
print(df["Month"].duplicated().sum())

print("\n5. Month Continuity:")

df["Month"] = pd.PeriodIndex(df["Month"], freq="M")

expected_months = pd.period_range(
    start=df["Month"].min(),
    end=df["Month"].max(),
    freq="M"
)

missing_months = expected_months.difference(df["Month"])

print("Expected months:", len(expected_months))
print("Available months:", len(df))
print("Missing months:", list(missing_months))

print("\n6. Zero Sales Months:")
print(df[df["Sales_Records"] == 0])

print("\n7. Basic Statistics:")
print(
    df[
        [
            "Sales_Records",
            "Recorded_Payment",
            "Unique_Courses",
            "Average_Recorded_Payment"
        ]
    ].describe()
)

print("\n8. First and Last Month:")
print("First:", df["Month"].min())
print("Last:", df["Month"].max())

print("\nVALIDATION COMPLETED")
