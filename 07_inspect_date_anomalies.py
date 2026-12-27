import pandas as pd

file_path = "data/raw/Copy of Outstanding Calls _ NYERAS.xlsx"

df = pd.read_excel(file_path, sheet_name="Main-Sheet")

df["Timestamp"] = pd.to_datetime(
    df["Timestamp"], errors="coerce"
)

df["date of registration"] = pd.to_datetime(
    df["date of registration"], errors="coerce"
)

# Compare registration date with timestamp
valid = df[
    df["Timestamp"].notna()
    & df["date of registration"].notna()
].copy()

valid["Date_Difference_Days"] = (
    valid["date of registration"] - valid["Timestamp"]
).dt.days

print("\nREGISTRATION DATE DISTRIBUTION")
print("=" * 70)

print("Before May 2025:",
      (valid["date of registration"] < "2025-05-01").sum())

print("After December 2026:",
      (valid["date of registration"] > "2026-12-31").sum())

print("\nDATE DIFFERENCE DISTRIBUTION")
print(valid["Date_Difference_Days"].describe())

print("\nEARLIEST REGISTRATION DATES")
print(
    valid.sort_values("date of registration")[
        ["Timestamp", "date of registration",
         "DOMAIN INTERESED"]
    ].head(10).to_string(index=False)
)

print("\nLATEST REGISTRATION DATES")
print(
    valid.sort_values("date of registration", ascending=False)[
        ["Timestamp", "date of registration",
         "DOMAIN INTERESED"]
    ].head(10).to_string(index=False)
)

print("\nDATE ANOMALY INSPECTION COMPLETED")