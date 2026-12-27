
import pandas as pd

FILE_PATH = "data/raw/Copy of Outstanding Calls _ NYERAS.xlsx"

df = pd.read_excel(FILE_PATH, sheet_name="Main-Sheet")

print("=" * 80)
print("EXACT COLUMN NAMES")
print("=" * 80)

for index, col in enumerate(df.columns):
    print(index, repr(col))

print("\nCOLUMN NAME CHECK COMPLETED")
