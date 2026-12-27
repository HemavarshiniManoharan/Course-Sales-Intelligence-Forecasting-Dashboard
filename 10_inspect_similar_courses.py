import pandas as pd
from difflib import SequenceMatcher

file_path = "data/raw/Copy of Outstanding Calls _ NYERAS.xlsx"

df = pd.read_excel(file_path, sheet_name="Main-Sheet")

courses = sorted(
    df["DOMAIN INTERESED"]
    .dropna()
    .astype(str)
    .str.strip()
    .str.upper()
    .unique()
)

print("\nPOSSIBLY SIMILAR COURSE NAMES")
print("=" * 80)

for i in range(len(courses)):
    for j in range(i + 1, len(courses)):
        score = SequenceMatcher(
            None, courses[i], courses[j]
        ).ratio()

        if 0.75 <= score < 1:
            print(
                f"{courses[i]}  <-->  {courses[j]}  "
                f"({score:.2f})"
            )

print("\nSIMILAR COURSE INSPECTION COMPLETED")