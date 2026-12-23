
import pandas as pd
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from pathlib import Path

# Find the project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# File locations
INPUT_FILE = BASE_DIR / "cleaned_data" / "final_cleaned_reviews.csv"
OUTPUT_FILE = Path(__file__).resolve().parent / "sentiment_analysis_results.csv"

# Load dataset
print("Loading dataset...")
df = pd.read_csv(INPUT_FILE, low_memory=False)

print("Dataset loaded successfully!")
print("Total reviews:", len(df))

# Check required columns
required_columns = ["brand_name", "review_text"]

for column in required_columns:
    if column not in df.columns:
        raise ValueError(f"Missing column: {column}")

# Initialise VADER
analyzer = SentimentIntensityAnalyzer()

# Analyse sentiment
def analyse_sentiment(review):
    if pd.isna(review) or str(review).strip() == "":
        return pd.Series([0.0, "Neutral"])

    score = analyzer.polarity_scores(str(review))["compound"]

    if score >= 0.05:
        sentiment = "Positive"
    elif score <= -0.05:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

    return pd.Series([score, sentiment])

print("Analysing reviews...")

df[["sentiment_score", "sentiment"]] = df["review_text"].apply(
    analyse_sentiment
)

# Display results
print("\nOverall sentiment:")
print(df["sentiment"].value_counts())

print("\nBrand-wise sentiment:")
print(pd.crosstab(df["brand_name"], df["sentiment"]))

# Save results
df.to_csv(OUTPUT_FILE, index=False)

print("\nVADER analysis completed successfully!")
print("Results saved at:", OUTPUT_FILE)



