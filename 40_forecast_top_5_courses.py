
import pandas as pd
import numpy as np

INPUT_FILE = "data/processed/complete_course_monthly_sales.csv"
VALIDATION_FILE = "data/processed/top_course_forecast_validation.csv"
OUTPUT_FILE = "data/processed/top_5_course_sales_forecast.csv"

df = pd.read_csv(INPUT_FILE)
validation = pd.read_csv(VALIDATION_FILE)

month_columns = [
    col for col in df.columns
    if col not in ["Course", "Total_Sales"]
]

# Select top 5 courses by historical sales
df["Total_Sales"] = df[month_columns].sum(axis=1)

top_courses = (
    df.sort_values("Total_Sales", ascending=False)
    .head(5)
)

forecast_months = ["2027-01", "2027-02", "2027-03"]

results = []

for _, row in top_courses.iterrows():

    course = row["Course"]
    history = row[month_columns].astype(float).tolist()

    # Choose the model with lower validation MAE
    course_validation = validation[
        validation["Course"] == course
    ]

    best_model = (
        course_validation
        .sort_values("MAE")
        .iloc[0]["Model"]
    )

    future_predictions = []

    for _ in range(3):

        if best_model == "Naive":
            prediction = history[-1]

        else:
            prediction = np.mean(history[-3:])

        prediction = max(0, prediction)

        future_predictions.append(round(prediction, 2))
        history.append(prediction)

    for month, prediction in zip(
        forecast_months,
        future_predictions
    ):
        results.append({
            "Course": course,
            "Selected_Model": best_model,
            "Month": month,
            "Forecast_Sales_Records": prediction
        })

forecast_df = pd.DataFrame(results)

print("=" * 90)
print("TOP 5 COURSE SALES FORECAST")
print("=" * 90)

print("\nSelected Models:")
print(
    forecast_df[
        ["Course", "Selected_Model"]
    ].drop_duplicates().to_string(index=False)
)

print("\nForecast Results:")
print(forecast_df.to_string(index=False))

forecast_df.to_csv(OUTPUT_FILE, index=False)

print("\nSaved to:", OUTPUT_FILE)
print("\nTOP 5 COURSE FORECAST COMPLETED")
