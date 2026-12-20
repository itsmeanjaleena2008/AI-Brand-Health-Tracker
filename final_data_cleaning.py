
import pandas as pd
import re
from pathlib import Path

# Project location
project = Path(r"C:\Users\HP\Downloads\Clinique_Project")

# Input and output locations
input_file = (
    project / "skincare_analysis" /
    "six_brands_skincare_reviews.csv"
)

output_folder = project / "cleaned_data"
output_folder.mkdir(exist_ok=True)

print("Loading dataset...")

df = pd.read_csv(input_file, low_memory=False)

print("Original records:", len(df))

# 1. Remove unnecessary index columns
df = df.loc[:, ~df.columns.str.startswith("Unnamed")]

# 2. Standardise brand names
df["brand_name"] = df["brand_name"].astype("string").str.strip()

# 3. Remove records without review text
df["review_text"] = df["review_text"].fillna("").astype(str)

df = df[df["review_text"].str.strip() != ""]

# 4. Clean review text
def clean_text(text):
    text = text.lower()
    text = re.sub(r"http\S+|www\S+", "", text)
    text = re.sub(r"<.*?>", "", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()

df["cleaned_review"] = df["review_text"].apply(clean_text)

# 5. Convert rating to numeric
df["rating"] = pd.to_numeric(df["rating"], errors="coerce")

# 6. Remove invalid ratings
df = df[df["rating"].between(1, 5)]

# 7. Convert dates
df["submission_time"] = pd.to_datetime(
    df["submission_time"], errors="coerce"
)

# 8. Remove exact duplicate records
df = df.drop_duplicates()

# 9. Remove duplicate reviews from the same brand
df = df.drop_duplicates(
    subset=["brand_name", "product_id", "review_text"],
    keep="first"
)
# Remove reviews that became empty after text cleaning
df = df[
    df["cleaned_review"].notna() &
    (df["cleaned_review"].str.strip() != "")
].copy()

# 10. Save cleaned dataset
output_file = output_folder / "final_cleaned_reviews.csv"

df.to_csv(output_file, index=False)

# 11. Generate brand summary
summary = df.groupby("brand_name").agg(
    total_reviews=("review_text", "count"),
    average_rating=("rating", "mean")
).reset_index()

summary.to_csv(
    output_folder / "cleaned_brand_summary.csv",
    index=False
)

print("\nCLEANING COMPLETED!")
print("Final records:", len(df))
print("\nReviews by brand:")
print(summary.to_string(index=False))
print("\nSaved files in:", output_folder)
