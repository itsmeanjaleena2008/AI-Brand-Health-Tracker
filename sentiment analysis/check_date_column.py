
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

file_path = BASE_DIR / "cleaned_data" / "final_cleaned_reviews.csv"

df = pd.read_csv(file_path, nrows=5, low_memory=False)

print("\nALL COLUMN NAMES:\n")

for column in df.columns:
    print(repr(column))

