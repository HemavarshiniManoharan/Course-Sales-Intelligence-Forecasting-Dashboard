
import pandas as pd

FILE_PATH = "data/raw/Copy of Outstanding Calls _ NYERAS.xlsx"

df = pd.read_excel(FILE_PATH, sheet_name="Main-Sheet")
df.columns = df.columns.astype(str).str.strip()

# Normalize course names and payment status
df["Course"] = (
    df["DOMAIN INTERESED"]
    .astype("string")
    .str.strip()
    .str.upper()
)

df["Payment_Status"] = (
    df["0olk"]
    .astype("string")
    .str.strip()
    .str.upper()
)

# Convert recorded payment amount
df["AMOUNT PAID"] = pd.to_numeric(
    df["AMOUNT PAID"],
    errors="coerce"
).fillna(0)

# Remove rows without course name for this summary
course_df = df[df["Course"].notna() & (df["Course"] != "")].copy()

# Create course-wise summary
summary = course_df.groupby("Course").agg(
    Total_Records=("Course", "size"),
    Paid=("Payment_Status", lambda x: (x == "PAID").sum()),
    Paid_Partial=("Payment_Status", lambda x: (x == "PAID PARTIAL").sum()),
    Not_Interested=("Payment_Status", lambda x: (x == "NOT INTERESTED").sum()),
    Not_Answered=("Payment_Status", lambda x: (x == "NOT ANSWERED").sum()),
    Recorded_Amount_Paid=("AMOUNT PAID", "sum")
).reset_index()

# Sort by total records
summary = summary.sort_values(
    by="Total_Records",
    ascending=False
)

print("=" * 100)
print("COURSE-WISE PAYMENT SUMMARY")
print("=" * 100)

print("\nTop 25 Courses:")
print(summary.head(25).to_string(index=False))

print("\n\nOverall Summary:")
print("Total courses:", summary["Course"].nunique())
print("Total records:", summary["Total_Records"].sum())
print("Total Paid:", summary["Paid"].sum())
print("Total Paid Partial:", summary["Paid_Partial"].sum())
print("Total Not Interested:", summary["Not_Interested"].sum())
print(
    "Total Recorded Amount Paid: ₹",
    f"{summary['Recorded_Amount_Paid'].sum():,.2f}"
)

# Save summary for future analysis
output_path = "data/processed/course_wise_payment_summary.csv"
summary.to_csv(output_path, index=False)

print("\nSummary saved to:", output_path)
print("\nCOURSE-WISE PAYMENT SUMMARY COMPLETED")
 