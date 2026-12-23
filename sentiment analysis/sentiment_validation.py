
import pandas as pd
import os

# Step 1: Load sentiment analysis results
df = pd.read_csv(
    "sentiment_analysis_results.csv",
    low_memory=False
)

# Step 2: Check required columns
required_columns = [
    "review_text",
    "sentiment",
    "sentiment_score"
]

missing_columns = [
    col for col in required_columns if col not in df.columns
]

if missing_columns:
    print("Missing columns:", missing_columns)
    print("Available columns:", df.columns.tolist())
    raise SystemExit

# Step 3: Remove rows with missing review text
df = df.dropna(subset=["review_text"])

# Step 4: Select 200 random reviews
sample_size = min(200, len(df))

sample = df.sample(
    n=sample_size,
    random_state=42
)

# Step 5: Select necessary columns
sample = sample[
    ["review_text", "sentiment", "sentiment_score"]
].copy()

# Step 6: Add manual validation column
sample["manual_sentiment"] = ""

# Step 7: Save validation sample in the current folder
output_file = "manual_validation_sample.csv"

sample.to_csv(
    output_file,
    index=False
)

# Step 8: Display confirmation
print("\nValidation sample created successfully!")
print("Total reviews:", len(sample))
print("Saved file:", os.path.abspath(output_file))
print("\nNext step: Open manual_validation_sample.csv")
print("and manually label each review.")

