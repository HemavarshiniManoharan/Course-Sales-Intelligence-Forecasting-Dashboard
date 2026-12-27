
import pandas as pd
import numpy as np

INPUT_FILE = "data/processed/complete_course_monthly_sales.csv"
OUTPUT_FILE = "data/processed/top_course_forecast_validation.csv"

df = pd.read_csv(INPUT_FILE)

month_columns = [
    col for col in df.columns
    if col not in ["Course", "Total_Sales"]
]

# Select top 5 courses by total sales
df["Total_Sales"] = df[month_columns].sum(axis=1)

top_courses = (
    df.sort_values("Total_Sales", ascending=False)
    .head(5)
)

results = []

for _, row in top_courses.iterrows():

    course = row["Course"]
    values = row[month_columns].astype(float).tolist()

    # Last 3 months for validation
    train = values[:-3]
    actual = values[-3:]

    naive_predictions = [
        train[-1],
        train[-1],
        train[-1]
    ]

    moving_values = train.copy()
    moving_predictions = []

    for _ in range(3):
        prediction = np.mean(moving_values[-3:])
        moving_predictions.append(prediction)
        moving_values.append(prediction)

    for model, predictions in [
        ("Naive", naive_predictions),
        ("Moving Average", moving_predictions)
    ]:

        mae = np.mean(
            np.abs(
                np.array(actual) - np.array(predictions)
            )
        )

        rmse = np.sqrt(
            np.mean(
                (np.array(actual) - np.array(predictions)) ** 2
            )
        )

        results.append({
            "Course": course,
            "Model": model,
            "MAE": round(mae, 2),
            "RMSE": round(rmse, 2)
        })

results_df = pd.DataFrame(results)

print("=" * 90)
print("TOP 5 COURSE FORECASTING VALIDATION")
print("=" * 90)

for course in top_courses["Course"]:
    print("\nCourse:", course)

    course_result = results_df[
        results_df["Course"] == course
    ]

    print(course_result.to_string(index=False))

results_df.to_csv(OUTPUT_FILE, index=False)

print("\nSaved to:", OUTPUT_FILE)
print("\nTOP COURSE VALIDATION COMPLETED")
