
import pandas as pd
import numpy as np

INPUT_FILE = "data/processed/complete_monthly_sales_data.csv"

df = pd.read_csv(INPUT_FILE)
df["Month"] = pd.PeriodIndex(df["Month"], freq="M")
df = df.sort_values("Month").reset_index(drop=True)

sales = df["Sales_Records"].astype(float).tolist()

# Last 6 months for rolling validation
validation_size = 6
start_index = len(sales) - validation_size

actual_values = []
naive_predictions = []
moving_predictions = []
ses_predictions = []
validation_months = []

alpha = 0.3

for i in range(start_index, len(sales)):

    history = sales[:i]
    actual = sales[i]

    # Naive forecast
    naive_prediction = history[-1]

    # Moving average forecast
    moving_prediction = np.mean(history[-3:])

    # Exponential smoothing forecast
    level = history[0]

    for value in history[1:]:
        level = alpha * value + (1 - alpha) * level

    ses_prediction = level

    validation_months.append(str(df.loc[i, "Month"]))
    actual_values.append(actual)
    naive_predictions.append(naive_prediction)
    moving_predictions.append(moving_prediction)
    ses_predictions.append(ses_prediction)


def calculate_metrics(actual, predicted):
    actual = np.array(actual, dtype=float)
    predicted = np.array(predicted, dtype=float)

    mae = np.mean(np.abs(actual - predicted))
    rmse = np.sqrt(np.mean((actual - predicted) ** 2))
    mape = np.mean(np.abs((actual - predicted) / actual)) * 100

    return round(mae, 2), round(rmse, 2), round(mape, 2)


models = {
    "Naive": naive_predictions,
    "Moving Average": moving_predictions,
    "Exponential Smoothing": ses_predictions
}

results = []

for name, predictions in models.items():
    mae, rmse, mape = calculate_metrics(
        actual_values,
        predictions
    )

    results.append({
        "Model": name,
        "MAE": mae,
        "RMSE": rmse,
        "MAPE_Percent": mape
    })


comparison = pd.DataFrame({
    "Month": validation_months,
    "Actual_Sales": actual_values,
    "Naive": naive_predictions,
    "Moving_Average": moving_predictions,
    "Exponential_Smoothing": ses_predictions
})

results_df = pd.DataFrame(results).sort_values("MAE")

print("=" * 90)
print("ROLLING SALES FORECAST VALIDATION")
print("=" * 90)

print("\nActual vs Predicted:")
print(comparison.to_string(index=False))

print("\nModel Evaluation:")
print(results_df.to_string(index=False))

print("\nBest Model Based on MAE:")
print(results_df.iloc[0]["Model"])

comparison.to_csv(
    "data/processed/rolling_validation_predictions.csv",
    index=False
)

results_df.to_csv(
    "data/processed/rolling_model_comparison.csv",
    index=False
)

print("\nValidation files saved successfully.")
print("\nROLLING VALIDATION COMPLETED")
