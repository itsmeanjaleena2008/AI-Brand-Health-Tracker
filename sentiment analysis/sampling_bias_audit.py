

import pandas as pd
from pathlib import Path

# 1. File locations
BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "cleaned_data" / "final_cleaned_reviews.csv"
OUTPUT_DIR = Path(__file__).resolve().parent

# 2. Load dataset
print("Loading cleaned dataset...")
df = pd.read_csv(INPUT_FILE, low_memory=False)

# Remove accidental spaces from column names
df.columns = df.columns.str.strip()

print("Total reviews:", len(df))

# 3. Convert submission_time into dates
df["submission_time"] = pd.to_datetime(
    df["submission_time"], errors="coerce"
)

# 4. Missing values audit
missing = df.isnull().sum().reset_index()
missing.columns = ["column", "missing_count"]
missing["missing_percentage"] = (
    missing["missing_count"] / len(df) * 100
).round(2)

missing.to_csv(
    OUTPUT_DIR / "missing_values_audit.csv", index=False
)

# 5. Duplicate review audit
duplicate_count = df.duplicated(
    subset=["brand_name", "review_text"]
).sum()

# 6. Brand distribution
brand_counts = (
    df.groupby("brand_name")
    .size()
    .reset_index(name="review_count")
)

brand_counts["percentage"] = (
    brand_counts["review_count"] / len(df) * 100
).round(2)

brand_counts.to_csv(
    OUTPUT_DIR / "brand_sampling_audit.csv", index=False
)

# 7. Year-wise distribution
df["review_year"] = df["submission_time"].dt.year

year_distribution = (
    df.groupby("review_year")
    .size()
    .reset_index(name="review_count")
)

year_distribution.to_csv(
    OUTPUT_DIR / "year_sampling_audit.csv", index=False
)

# 8. Rating distribution
rating_distribution = (
    df.groupby(["brand_name", "rating"])
    .size()
    .reset_index(name="review_count")
)

rating_distribution.to_csv(
    OUTPUT_DIR / "rating_sampling_audit.csv", index=False
)

# 9. Product distribution
product_distribution = (
    df.groupby(["brand_name", "product_name"])
    .size()
    .reset_index(name="review_count")
)

product_distribution.to_csv(
    OUTPUT_DIR / "product_sampling_audit.csv", index=False
)

# 10. Print audit results
print("\nSAMPLING BIAS AUDIT")

print("\nBrand distribution:")
print(brand_counts.to_string(index=False))

print("\nYear distribution:")
print(year_distribution.to_string(index=False))

print("\nDuplicate reviews:", duplicate_count)

print(
    "\nMissing submission dates:",
    df["submission_time"].isna().sum()
)

print("\nSampling bias audit completed successfully!")

print("\nAudit files saved in:", OUTPUT_DIR)
