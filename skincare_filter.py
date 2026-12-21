
import pandas as pd
from pathlib import Path

project = Path(r"C:\Users\HP\Downloads\Clinique_Project")

reviews = pd.read_csv(
    project / "selected_brand_data" / "selected_six_brands.csv",
    low_memory=False
)

products = pd.read_csv(
    project / "dataset" / "6.csv",
    low_memory=False
)

# Get product categories from the product catalogue
category_columns = [
    "product_id",
    "primary_category",
    "secondary_category",
    "tertiary_category"
]

product_categories = products[category_columns].drop_duplicates(
    subset="product_id"
)

# Attach product categories to reviews
reviews = reviews.merge(
    product_categories,
    on="product_id",
    how="left",
    suffixes=("", "_catalogue")
)

# Use catalogue category where review category is missing
if "primary_category_catalogue" in reviews.columns:
    reviews["primary_category"] = reviews[
        "primary_category"
    ].fillna(reviews["primary_category_catalogue"])

# Keep skincare products only
skincare = reviews[
    reviews["primary_category"]
    .astype("string")
    .str.strip()
    .str.casefold()
    .eq("skincare")
].copy()

# Apply common comparison period
skincare["submission_time"] = pd.to_datetime(
    skincare["submission_time"], errors="coerce"
)

skincare = skincare[
    skincare["submission_time"].between(
        "2017-07-26", "2023-03-19"
    )
].copy()

# Count reviews by brand
summary = skincare.groupby("brand_name").agg(
    total_reviews=("review_text", "size"),
    earliest_date=("submission_time", "min"),
    latest_date=("submission_time", "max")
).reset_index()

print("\nSKINCARE REVIEWS WITHIN COMMON TIMELINE")
print(summary.to_string(index=False))

# Save results
output = project / "skincare_analysis"
output.mkdir(exist_ok=True)

skincare.to_csv(
    output / "six_brands_skincare_reviews.csv",
    index=False
)

summary.to_csv(
    output / "six_brands_skincare_summary.csv",
    index=False
)

print("\nSkincare filtering completed!")
