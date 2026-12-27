
import pandas as pd
import numpy as np

INPUT_FILE = "data/processed/complete_top_course_monthly_payment.csv"
VALIDATION_FILE = "data/processed/top_course_payment_validation.csv"
OUTPUT_FILE = "data/processed/top_5_course_payment_forecast.csv"

df = pd.read_csv(INPUT_FILE)
validation = pd.read_csv(VALIDATION_FILE)

month_columns = [
    col for col in df.columns
    if col not in ["Course", "Total_Recorded_Payment"]
]

forecast_months = ["2027-01", "2027-02", "2027-03"]

results = []

for _, row in df.iterrows():

    course = row["Course"]
    history = row[month_columns].astype(float).tolist()

    # Select model with lower validation MAE
    course_validation = validation[
        validation["Course"] == course
    ]

    best_model = (
        course_validation
        .sort_values("MAE")
        .iloc[0]["Model"]
    )

    predictions = []

    for _ in range(3):

        if best_model == "Naive":
            prediction = history[-1]

        else:
            prediction = np.mean(history[-3:])

        prediction = max(0, prediction)

        predictions.append(round(prediction, 2))
        history.append(prediction)

    for month, prediction in zip(
        forecast_months,
        predictions
    ):

        results.append({
            "Course": course,
            "Selected_Model": best_model,
            "Month": month,
            "Forecast_Recorded_Payment": prediction
        })

forecast_df = pd.DataFrame(results)

print("=" * 90)
print("TOP 5 COURSE PAYMENT FORECAST")
print("=" * 90)

print("\nSelected Models:")
print(
    forecast_df[
        ["Course", "Selected_Model"]
    ].drop_duplicates().to_string(index=False)
)

print("\nForecast Results:")
print(forecast_df.to_string(index=False))

print("\nCourse-wise 3-Month Forecast Total:")
summary = (
    forecast_df.groupby("Course")["Forecast_Recorded_Payment"]
    .sum()
    .reset_index(name="Total_3M_Forecast")
)

print(summary.to_string(index=False))

forecast_df.to_csv(OUTPUT_FILE, index=False)

print("\nSaved to:", OUTPUT_FILE)
print("\nTOP 5 COURSE PAYMENT FORECAST COMPLETED")
