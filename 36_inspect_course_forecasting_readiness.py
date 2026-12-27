
import pandas as pd

INPUT_FILE = "data/processed/course_monthly_sales_trend.csv"

df = pd.read_csv(INPUT_FILE)

print("=" * 90)
print("COURSE-WISE FORECASTING READINESS")
print("=" * 90)

print("\n1. Dataset Shape:")
print(df.shape)

print("\n2. Column Names:")
print(df.columns.tolist())

print("\n3. First 10 Rows:")
print(df.head(10).to_string(index=False))

print("\n4. Missing Values:")
print(df.isnull().sum())

print("\n5. Course Count:")
print(df.iloc[:, 0].nunique())

print("\n6. Monthly Data Columns:")
print(df.columns.tolist()[1:])

print("\n7. Courses with Highest Total Sales:")

course_column = df.columns[0]
month_columns = df.columns[1:]

df["Total_Sales"] = df[month_columns].sum(axis=1)

print(
    df[[course_column, "Total_Sales"]]
    .sort_values("Total_Sales", ascending=False)
    .head(20)
    .to_string(index=False)
)

print("\nCOURSE FORECASTING READINESS INSPECTION COMPLETED")
