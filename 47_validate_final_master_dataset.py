
import pandas as pd

INPUT_FILE = "data/processed/course_forecast_master.csv"

df = pd.read_csv(INPUT_FILE)

print("=" * 90)
print("FINAL MASTER DATASET QUALITY VALIDATION")
print("=" * 90)

# 1. Dataset information
print("\n1. Dataset Shape:")
print(df.shape)

# 2. Duplicate courses
print("\n2. Duplicate Course Names:")
print(df["Course"].duplicated().sum())

# 3. Missing values
print("\n3. Missing Values:")
print(df.isnull().sum().to_string())

# 4. Negative historical sales
print("\n4. Negative Historical Sales:")
print((df["Historical_Sales_Total"] < 0).sum())

# 5. Negative historical payments
print("\n5. Negative Historical Recorded Payments:")
print((df["Historical_Recorded_Payment"] < 0).sum())

# 6. Forecast availability
print("\n6. Forecast Availability:")
print(df["Forecast_Availability"].value_counts().to_string())

# 7. Forecast consistency
forecast_courses = df[
    df["Forecast_Availability"] == "Top 5 Forecast Available"
]

print("\n7. Forecast Course Count:")
print(len(forecast_courses))

print("\n8. Forecast Sales Missing Values:")
print(forecast_courses["Forecast_Sales_3M"].isna().sum())

print("\n9. Forecast Payment Missing Values:")
print(forecast_courses["Forecast_Recorded_Payment_3M"].isna().sum())

# 10. Summary
print("\n10. Final Summary:")
print("Total Courses:", len(df))
print("Unique Courses:", df["Course"].nunique())
print("Forecast Courses:", len(forecast_courses))

if (
    df["Course"].duplicated().sum() == 0
    and df["Historical_Sales_Total"].ge(0).all()
    and df["Historical_Recorded_Payment"].ge(0).all()
    and len(forecast_courses) == 5
    and forecast_courses["Forecast_Sales_3M"].notna().all()
    and forecast_courses["Forecast_Recorded_Payment_3M"].notna().all()
):
    print("\nFINAL MASTER DATASET VALIDATION PASSED")
else:
    print("\nVALIDATION ISSUES FOUND - REVIEW REQUIRED")

print("\nVALIDATION COMPLETED")
