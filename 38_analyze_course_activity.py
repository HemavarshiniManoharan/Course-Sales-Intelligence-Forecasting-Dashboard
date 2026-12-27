
import pandas as pd

INPUT_FILE = "data/processed/complete_course_monthly_sales.csv"
OUTPUT_FILE = "data/processed/course_activity_analysis.csv"

df = pd.read_csv(INPUT_FILE)

month_columns = [
    col for col in df.columns
    if col not in ["Course", "Total_Sales"]
]

df["Total_Sales"] = df[month_columns].sum(axis=1)

df["Active_Months"] = (
    df[month_columns] > 0
).sum(axis=1)

df["Zero_Sales_Months"] = (
    df[month_columns] == 0
).sum(axis=1)

df["Average_Monthly_Sales"] = (
    df["Total_Sales"] / len(month_columns)
)

# Activity classification based on 19-month total
def classify_course(total):
    if total >= 100:
        return "HIGH"
    elif total >= 30:
        return "MEDIUM"
    else:
        return "LOW"

df["Activity_Level"] = df["Total_Sales"].apply(
    classify_course
)

result = df[
    [
        "Course",
        "Total_Sales",
        "Active_Months",
        "Zero_Sales_Months",
        "Average_Monthly_Sales",
        "Activity_Level"
    ]
].sort_values(
    "Total_Sales",
    ascending=False
)

print("=" * 90)
print("COURSE ACTIVITY ANALYSIS")
print("=" * 90)

print("\nActivity Level Distribution:")
print(result["Activity_Level"].value_counts())

print("\nTop 15 Courses:")
print(result.head(15).to_string(index=False))

print("\nLow Activity Courses:")
print(
    result[result["Activity_Level"] == "LOW"]
    .to_string(index=False)
)

result.to_csv(OUTPUT_FILE, index=False)

print("\nSaved to:", OUTPUT_FILE)
print("\nCOURSE ACTIVITY ANALYSIS COMPLETED")
