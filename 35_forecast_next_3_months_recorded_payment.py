
import pandas as pd

INPUT_FILE = "data/processed/complete_monthly_sales_data.csv"
OUTPUT_FILE = "data/processed/next_3_months_payment_forecast.csv"

df = pd.read_csv(INPUT_FILE)

df["Month"] = pd.PeriodIndex(df["Month"], freq="M")
df = df.sort_values("Month").reset_index(drop=True)

# Last complete month's recorded payment
last_payment = float(df["Recorded_Payment"].iloc[-1])

forecast_months = pd.period_range(
    start=df["Month"].iloc[-1] + 1,
    periods=3,
    freq="M"
)

forecast = pd.DataFrame({
    "Month": forecast_months.astype(str),
    "Forecast_Recorded_Payment": [round(last_payment, 2)] * 3
})

print("=" * 80)
print("NEXT 3 MONTHS RECORDED PAYMENT FORECAST")
print("=" * 80)

print("\nSelected Model: Naive Forecast")
print("Last complete month:", df["Month"].iloc[-1])
print("Last month's recorded payment:", last_payment)

print("\nForecast:")
print(forecast.to_string(index=False))

forecast.to_csv(OUTPUT_FILE, index=False)

print("\nSaved to:", OUTPUT_FILE)
print("\nPAYMENT FORECAST COMPLETED")
