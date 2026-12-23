
import pandas as pd
from pathlib import Path

# 1. File locations
BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "sentiment analysis" / "sentiment_analysis_results.csv"
OUTPUT_FILE = Path(__file__).resolve().parent / "theme_extraction_results.csv"

# 2. Load sentiment results
print("Loading review data...")
df = pd.read_csv(INPUT_FILE, low_memory=False)

print("Total reviews:", len(df))

# 3. Define themes and keywords
themes = {
    "Hydration and Moisturisation": [
        "hydration", "moistur", "dry skin", "hydrating", "dryness"
    ],
    "Acne and Breakouts": [
        "acne", "pimple", "breakout", "blemish", "pores"
    ],
    "Anti-Ageing": [
        "wrinkle", "fine lines", "anti aging", "anti-ageing",
        "firming", "ageing"
    ],
    "Texture and Absorption": [
        "texture", "smooth", "lightweight", "sticky", "greasy",
        "absorb", "consistency"
    ],
    "Fragrance": [
        "fragrance", "scent", "smell", "perfume", "odor"
    ],
    "Product Effectiveness": [
        "effective", "results", "works", "improvement",
        "benefit", "noticeable"
    ],
    "Price and Value": [
        "price", "expensive", "cost", "affordable", "value", "worth"
    ],
    "Packaging": [
        "packaging", "bottle", "container", "pump", "dispenser"
    ],
    "Skin Irritation and Sensitivity": [
        "irritation", "redness", "sensitive", "burning",
        "reaction", "itching"
    ]
}

# 4. Identify themes in each review
def extract_themes(review):
    if pd.isna(review) or str(review).strip() == "":
        return "No theme identified"

    review = str(review).lower()

    matched_themes = []

    for theme, keywords in themes.items():
        if any(keyword in review for keyword in keywords):
            matched_themes.append(theme)

    if matched_themes:
        return "; ".join(matched_themes)

    return "Other / Unclassified"

# 5. Apply theme extraction
print("Extracting themes...")

df["themes"] = df["review_text"].apply(extract_themes)

# 6. Create one row per review-theme combination
theme_rows = df[
    ["brand_name", "sentiment", "themes"]
].copy()

theme_rows["themes"] = theme_rows["themes"].str.split("; ")
theme_rows = theme_rows.explode("themes")

# 7. Calculate brand-wise theme counts
theme_summary = (
    theme_rows.groupby(["brand_name", "themes"])
    .size()
    .reset_index(name="review_count")
)

# 8. Save outputs
df.to_csv(OUTPUT_FILE, index=False)

SUMMARY_FILE = Path(__file__).resolve().parent / "theme_summary.csv"
theme_summary.to_csv(SUMMARY_FILE, index=False)

print("\nTheme extraction completed!")
print("\nTheme summary:")
print(theme_summary.to_string(index=False))

print("\nFiles saved:")
print(OUTPUT_FILE)
print(SUMMARY_FILE)

