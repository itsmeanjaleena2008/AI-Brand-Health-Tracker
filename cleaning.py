

from pathlib import Path
import pandas as pd

# Location of your seven CSV files
folder = Path(r"C:\Users\HP\Downloads\Clinique_Project\dataset")

csv_files = sorted(folder.glob("*.csv"))

print("Total CSV files found:", len(csv_files))

for file in csv_files:
    print("\n" + "=" * 60)
    print("FILE:", file.name)

    try:
        df = pd.read_csv(file, encoding="utf-8-sig", low_memory=False)

    except UnicodeDecodeError:
        df = pd.read_csv(file, encoding="latin1", low_memory=False)

    print("Rows:", df.shape[0])
    print("Columns:", df.shape[1])
    print("\nColumn names:")
    print(df.columns.tolist())
    print("\nFirst 3 records:")
    print(df.head(3).to_string())

