
import pandas as pd

INPUT_FILE = "data/processed/overall_monthly_sales_summary.csv"
OUTPUT_FILE = "data/processed/complete_monthly_sales_data.csv"

df = pd.read_csv(INPUT_FILE)

df["Month"] = pd.PeriodIndex(df["Month"], freq="M")

# Keep only complete months: May 2025 to November 2026
complete_df = df[
    df["Month"] < pd.Period("2026-12", freq="M")
].copy()

complete_df["Month"] = complete_df["Month"].astype(str)

complete_df.to_csv(OUTPUT_FILE, index=False)

print("=" * 80)
print("COMPLETE MONTHLY DATA PREPARATION")
print("=" * 80)

print("\nTotal complete months:", len(complete_df))
print("First month:", complete_df["Month"].iloc[0])
print("Last month:", complete_df["Month"].iloc[-1])

print("\nDecember 2026 excluded from training data.")
print("\nPrepared data preview:")
print(complete_df.tail(5).to_string(index=False))

print("\nSaved to:", OUTPUT_FILE)
print("\nDATA PREPARATION COMPLETED")
