
import pandas as pd
from pathlib import Path

folder = Path(r"C:\Users\HP\Downloads\Clinique_Project\dataset")

files = ["1.csv", "2.csv", "3.csv", "4.csv", "5.csv", "7.csv"]

brands = [
    "CLINIQUE",
    "Kiehl's Since 1851",
    "Murad",
    "Origins",
    "Shiseido",
    "Estée Lauder"
]

all_data = []

for filename in files:
    df = pd.read_csv(folder / filename, low_memory=False)

    df["brand_name"] = df["brand_name"].astype("string").str.strip()
    df["submission_time"] = pd.to_datetime(
        df["submission_time"], errors="coerce"
    )

    df = df[df["brand_name"].str.casefold().isin(
        [brand.casefold() for brand in brands]
    )]

    all_data.append(df)

combined = pd.concat(all_data, ignore_index=True)

# Review counts and date ranges
summary = combined.groupby("brand_name").agg(
    total_reviews=("review_text", "size"),
    earliest_review=("submission_time", "min"),
    latest_review=("submission_time", "max")
).reset_index()

print("\nSELECTED BRAND ANALYSIS")
print(summary.to_string(index=False))

# Save selected reviews and summary
output = folder.parent / "selected_brand_data"
output.mkdir(exist_ok=True)

combined.to_csv(
    output / "selected_six_brands.csv",
    index=False
)

summary.to_csv(
    output / "brand_summary.csv",
    index=False
)

print("\nAnalysis completed successfully!")
print("Files saved in:", output)
