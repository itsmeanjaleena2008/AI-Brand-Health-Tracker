
import pandas as pd
from pathlib import Path

# File locations
BASE_DIR = Path(__file__).resolve().parent.parent
FOLDER = Path(__file__).resolve().parent

INPUT_FILE = FOLDER / "sentiment_analysis_results.csv"
THEME_FILE = FOLDER / "theme_summary.csv"
OUTPUT_FILE = FOLDER / "brand_kpi_summary.csv"

# Load data
df = pd.read_csv(INPUT_FILE, low_memory=False)
theme_df = pd.read_csv(THEME_FILE)

print("Calculating brand KPIs...")

# Calculate sentiment percentages
sentiment_counts = pd.crosstab(
    df["brand_name"], df["sentiment"]
)

sentiment_percentages = pd.crosstab(
    df["brand_name"],
    df["sentiment"],
    normalize="index"
) * 100

# Calculate total reviews
kpi = df.groupby("brand_name").agg(
    total_reviews=("review_text", "count")
)

# Add sentiment percentages
for sentiment in ["Positive", "Negative", "Neutral"]:
    if sentiment in sentiment_percentages.columns:
        kpi[f"{sentiment.lower()}_percentage"] = (
            sentiment_percentages[sentiment].round(2)
        )
    else:
        kpi[f"{sentiment.lower()}_percentage"] = 0

# Add average rating if available
if "rating" in df.columns:
    kpi["average_rating"] = (
        df.groupby("brand_name")["rating"].mean().round(2)
    )

# Identify most frequent theme for each brand
top_themes = (
    theme_df.sort_values(
        ["brand_name", "review_count"],
        ascending=[True, False]
    )
    .drop_duplicates("brand_name")
    .set_index("brand_name")["themes"]
)

kpi["most_frequent_theme"] = top_themes

# Save KPI report
kpi = kpi.reset_index()
kpi.to_csv(OUTPUT_FILE, index=False)

print("\nBRAND KPI SUMMARY")
print(kpi.to_string(index=False))

print("\nKPI analysis completed successfully!")
print("Saved at:", OUTPUT_FILE)

