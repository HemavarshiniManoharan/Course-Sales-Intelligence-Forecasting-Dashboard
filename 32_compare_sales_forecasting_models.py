
import pandas as pd
import numpy as np

INPUT_FILE = "data/processed/complete_monthly_sales_data.csv"

df = pd.read_csv(INPUT_FILE)

df["Month"] = pd.PeriodIndex(df["Month"], freq="M")
df = df.sort_values("Month").reset_index(drop=True)

# Last 3 months for validation
train = df.iloc[:-3].copy()
test = df.iloc[-3:].copy()

train_values = train["Sales_Records"].astype(float).tolist()
actual_values = test["Sales_Records"].astype(float).tolist()

# 1. Naive Forecast
naive_forecast = [
    train_values[-1],
    train_values[-1],
    train_values[-1]
]

# 2. Moving Average Forecast (3 months)
moving_values = train_values.copy()
moving_forecast = []

for _ in range(3):
    prediction = np.mean(moving_values[-3:])
    moving_forecast.append(prediction)
    moving_values.append(prediction)

# 3. Simple Exponential Smoothing
alpha = 0.3
level = train_values[0]

for value in train_values[1:]:
    level = alpha * value + (1 - alpha) * level

ses_forecast = [level, level, level]

# Evaluation metrics
def calculate_metrics(actual, predicted):
    actual = np.array(actual, dtype=float)
    predicted = np.array(predicted, dtype=float)

    mae = np.mean(np.abs(actual - predicted))
    rmse = np.sqrt(np.mean((actual - predicted) ** 2))
    mape = np.mean(np.abs((actual - predicted) / actual)) * 100

    return mae, rmse, mape


models = {
    "Naive": naive_forecast,
    "Moving Average": moving_forecast,
    "Exponential Smoothing": ses_forecast
}

results = []

for model_name, predictions in models.items():
    mae, rmse, mape = calculate_metrics(
        actual_values,
        predictions
    )

    results.append({
        "Model": model_name,
        "MAE": round(mae, 2),
        "RMSE": round(rmse, 2),
        "MAPE_Percent": round(mape, 2)
    })

results_df = pd.DataFrame(results)
results_df = results_df.sort_values("MAE").reset_index(drop=True)

print("=" * 90)
print("SALES FORECASTING MODEL COMPARISON")
print("=" * 90)

print("\nTraining Period:")
print(train["Month"].min(), "to", train["Month"].max())

print("\nValidation Period:")
print(test["Month"].min(), "to", test["Month"].max())

print("\nActual vs Predicted Sales:")

comparison = pd.DataFrame({
    "Month": test["Month"].astype(str),
    "Actual_Sales": actual_values,
    "Naive": naive_forecast,
    "Moving_Average": moving_forecast,
    "Exponential_Smoothing": ses_forecast
})

print(comparison.to_string(index=False))

print("\nModel Evaluation:")
print(results_df.to_string(index=False))

print("\nBest Model Based on MAE:")
print(results_df.iloc[0]["Model"])

results_df.to_csv(
    "data/processed/sales_model_comparison.csv",
    index=False
)

comparison.to_csv(
    "data/processed/sales_validation_predictions.csv",
    index=False
)

print("\nComparison files saved successfully.")
print("\nMODEL COMPARISON COMPLETED")
