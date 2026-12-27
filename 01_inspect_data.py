import pandas as pd
from pathlib import Path

# Excel file path
file_path = Path("data/raw/Copy of Outstanding Calls _ NYERAS.xlsx")

print("=" * 60)
print("COURSE SALES FORECASTING - DATA INSPECTION")
print("=" * 60)

# Read all sheet names
excel_file = pd.ExcelFile(file_path)

print(f"\nTotal number of sheets: {len(excel_file.sheet_names)}")

print("\nSHEET NAMES:")
for index, sheet in enumerate(excel_file.sheet_names, start=1):
    print(f"{index}. {sheet}")

# Inspect Main-Sheet
if "Main-Sheet" in excel_file.sheet_names:

    df = pd.read_excel(file_path, sheet_name="Main-Sheet")

    print("\n" + "=" * 60)
    print("MAIN-SHEET DETAILS")
    print("=" * 60)

    print(f"\nRows: {df.shape[0]}")
    print(f"Columns: {df.shape[1]}")

    print("\nCOLUMN NAMES:")
    for column in df.columns:
        print(column)

    print("\nFIRST 5 RECORDS:")
    print(df.head().to_string())

else:
    print("\nMain-Sheet not found. Please check the sheet names.")