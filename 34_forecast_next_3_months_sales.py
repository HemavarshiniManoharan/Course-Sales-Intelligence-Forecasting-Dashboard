
import pandas as pd

INPUT_FILE = "data/processed/complete_monthly_sales_data.csv"
OUTPUT_FILE = "data/processed/next_3_months_sales_forecast.csv"

df = pd.read_csv(INPUT_FILE)

df["Month"] = pd.PeriodIndex(df["Month"], freq="M")
df = df.sort_values("Month").reset_index(drop=True)

# Naive model: last observed complete month's sales
last_sales = float(df["Sales_Records"].iloc[-1])

forecast_months = pd.period_range(
    start=df["Month"].iloc[-1] + 1,
    periods=3,
    freq="M"
)

forecast = pd.DataFrame({
    "Month": forecast_months.astype(str),
    "Forecast_Sales_Records": [round(last_sales)] * 3
})

print("=" * 80)
print("NEXT 3 MONTHS SALES FORECAST")
print("=" * 80)

print("\nSelected Model: Naive Forecast")
print("Last complete month:", df["Month"].iloc[-1])
print("Last month's sales:", int(last_sales))

print("\nForecast:")
print(forecast.to_string(index=False))

forecast.to_csv(OUTPUT_FILE, index=False)

print("\nSaved to:", OUTPUT_FILE)
print("\nSALES FORECAST COMPLETED")
