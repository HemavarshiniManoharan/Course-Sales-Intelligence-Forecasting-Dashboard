
import pandas as pd

SALES_FILE = "data/processed/complete_course_monthly_sales.csv"

# Full course payment dataset, not top-5-only dataset
PAYMENT_FILE = "data/processed/course_monthly_recorded_payment.csv"

SALES_FORECAST_FILE = "data/processed/top_5_course_sales_forecast.csv"
PAYMENT_FORECAST_FILE = "data/processed/top_5_course_payment_forecast.csv"

OUTPUT_FILE = "data/processed/course_forecast_master.csv"

# --------------------------------------------------
# 1. Load datasets
# --------------------------------------------------

sales_df = pd.read_csv(SALES_FILE)
payment_df = pd.read_csv(PAYMENT_FILE)

sales_forecast = pd.read_csv(SALES_FORECAST_FILE)
payment_forecast = pd.read_csv(PAYMENT_FORECAST_FILE)

# --------------------------------------------------
# 2. Historical sales: May 2025 - November 2026
# --------------------------------------------------

sales_months = [
    col for col in sales_df.columns
    if col not in ["Course", "Total_Sales"]
]

sales_summary = sales_df[
    ["Course"] + sales_months
].copy()

sales_summary["Historical_Sales_Total"] = (
    sales_summary[sales_months].sum(axis=1)
)

# --------------------------------------------------
# 3. Historical recorded payments
# Exclude partial December 2026
# --------------------------------------------------

payment_months = [
    col for col in payment_df.columns
    if col.startswith(("2025-", "2026-"))
    and col != "2026-12"
]

payment_summary = payment_df[
    ["Course"] + payment_months
].copy()

for col in payment_months:
    payment_summary[col] = pd.to_numeric(
        payment_summary[col],
        errors="coerce"
    ).fillna(0)

payment_summary["Historical_Recorded_Payment"] = (
    payment_summary[payment_months].sum(axis=1)
)

payment_summary = payment_summary[
    ["Course", "Historical_Recorded_Payment"]
]

# --------------------------------------------------
# 4. Forecast sales summary
# --------------------------------------------------

sales_forecast_summary = (
    sales_forecast
    .groupby("Course")
    .agg(
        Forecast_Sales_3M=(
            "Forecast_Sales_Records",
            "sum"
        )
    )
    .reset_index()
)

# --------------------------------------------------
# 5. Forecast payment summary
# --------------------------------------------------

payment_forecast_summary = (
    payment_forecast
    .groupby("Course")
    .agg(
        Forecast_Recorded_Payment_3M=(
            "Forecast_Recorded_Payment",
            "sum"
        )
    )
    .reset_index()
)

# --------------------------------------------------
# 6. Merge all datasets
# --------------------------------------------------

master_df = sales_summary.merge(
    payment_summary,
    on="Course",
    how="left"
)

master_df = master_df.merge(
    sales_forecast_summary,
    on="Course",
    how="left"
)

master_df = master_df.merge(
    payment_forecast_summary,
    on="Course",
    how="left"
)

# --------------------------------------------------
# 7. Forecast availability
# --------------------------------------------------

master_df["Forecast_Availability"] = (
    master_df["Forecast_Sales_3M"]
    .notna()
    .map({
        True: "Top 5 Forecast Available",
        False: "Historical Data Only"
    })
)

# --------------------------------------------------
# 8. Sort courses
# --------------------------------------------------

master_df = master_df.sort_values(
    "Historical_Sales_Total",
    ascending=False
).reset_index(drop=True)

# --------------------------------------------------
# 9. Validation
# --------------------------------------------------

print("=" * 100)
print("COURSE FORECAST MASTER DATASET VALIDATION")
print("=" * 100)

print("\nDataset Shape:")
print(master_df.shape)

print("\nMissing Historical Payment Values:")
print(master_df["Historical_Recorded_Payment"].isna().sum())

print("\nTop 10 Courses:")
print(
    master_df[
        [
            "Course",
            "Historical_Sales_Total",
            "Historical_Recorded_Payment",
            "Forecast_Sales_3M",
            "Forecast_Recorded_Payment_3M",
            "Forecast_Availability"
        ]
    ].head(10).to_string(index=False)
)

print("\nForecast Availability:")
print(
    master_df["Forecast_Availability"]
    .value_counts()
    .to_string()
)

# --------------------------------------------------
# 10. Save
# --------------------------------------------------

master_df.to_csv(OUTPUT_FILE, index=False)

print("\nSaved to:", OUTPUT_FILE)
print("\nMASTER DATASET VALIDATION COMPLETED")
