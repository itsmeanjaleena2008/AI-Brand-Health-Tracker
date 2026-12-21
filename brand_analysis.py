
import pandas as pd
from pathlib import Path

folder = Path(r"C:\Users\HP\Downloads\Clinique_Project\dataset")

review_files = [
    folder / "1.csv",
    folder / "2.csv",
    folder / "3.csv",
    folder / "4.csv",
    folder / "5.csv",
    folder / "7.csv"
]

all_reviews = []

for file in review_files:
    print("Reading:", file.name)

    df = pd.read_csv(file, encoding="utf-8-sig", low_memory=False)

    df["source_file"] = file.name
    all_reviews.append(df)

# Combine review datasets
reviews = pd.concat(all_reviews, ignore_index=True)

# Remove extra spaces from brand names
reviews["brand_name"] = reviews["brand_name"].astype("string").str.strip()

# Count reviews by brand
brand_counts = (
    reviews.groupby("brand_name")
    .size()
    .sort_values(ascending=False)
)

print("\nTOTAL REVIEWS:", len(reviews))

print("\nTOP 30 BRANDS:")
print(brand_counts.head(30))

# Check Clinique reviews
print("\nCLINIQUE REVIEW COUNT:")
print(
    reviews[
        reviews["brand_name"].str.contains(
            "Clinique", case=False, na=False
        )
    ].shape[0]
)

# Check date range
reviews["submission_time"] = pd.to_datetime(
    reviews["submission_time"], errors="coerce"
)

print("\nREVIEW DATE RANGE:")
print("Earliest:", reviews["submission_time"].min())
print("Latest:", reviews["submission_time"].max())

# Save brand counts
brand_counts.to_csv(
    folder.parent / "brand_review_counts.csv",
    header=["review_count"]
)

print("\nBrand analysis completed!")
