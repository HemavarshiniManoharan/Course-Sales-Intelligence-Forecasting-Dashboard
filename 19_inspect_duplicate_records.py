
import pandas as pd

FILE_PATH = "data/raw/Copy of Outstanding Calls _ NYERAS.xlsx"

print("Loading Main-Sheet...")
df = pd.read_excel(FILE_PATH, sheet_name="Main-Sheet")

# Remove accidental spaces from column headings
df.columns = df.columns.astype(str).str.strip()

def find_column(keyword):
    matches = [
        col for col in df.columns
        if keyword.lower() in col.lower()
    ]
    return matches[0] if matches else None

course_col = find_column("DOMAIN INTERESED")
phone_col = find_column("PHONE NUMBER")
price_col = find_column("PRICING PITCHED")
paid_col = find_column("AMOUNT PAID")
date_col = find_column("date of registration")
status_col = find_column("0olk")

print("\nDetected columns:")
for name, col in {
    "Course": course_col,
    "Phone": phone_col,
    "Price": price_col,
    "Amount Paid": paid_col,
    "Registration Date": date_col,
    "Payment Status": status_col
}.items():
    print(f"{name}: {col}")

# 1. Exact duplicates
print("\n" + "=" * 80)
print("1. EXACT DUPLICATE ROWS")
print("=" * 80)

duplicates = df[df.duplicated(keep=False)]

print("Rows involved in duplicate groups:", len(duplicates))
print("Excess duplicate rows:", df.duplicated().sum())

if not duplicates.empty:
    print(duplicates[
        [c for c in [course_col, price_col, paid_col, date_col, status_col]
         if c is not None]
    ].to_string(index=False))

# 2. Same phone + same course
print("\n" + "=" * 80)
print("2. SAME PHONE + SAME COURSE")
print("=" * 80)

if phone_col and course_col:
    valid = df[
        df[phone_col].notna() &
        df[course_col].notna()
    ]

    phone_course = valid[
        valid.duplicated(
            subset=[phone_col, course_col],
            keep=False
        )
    ]

    print("Rows involved:", len(phone_course))

    if not phone_course.empty:
        columns = [
            c for c in [
                phone_col, course_col, price_col,
                paid_col, date_col, status_col
            ] if c is not None
        ]
        print(phone_course[columns].to_string(index=False))
else:
    print("Required columns not found.")

print("\nDUPLICATE INSPECTION COMPLETED")
