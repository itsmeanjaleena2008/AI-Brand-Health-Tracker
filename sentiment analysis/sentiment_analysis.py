
import pandas as pd
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
df = pd.read_csv("final_cleaned_reviews.csv", low_memory=False
    low_memory=False)

# 2. Create the VADER analyser
analyzer = SentimentIntensityAnalyzer()

# 3. Calculate sentiment scores
def analyse_sentiment(review):
    if pd.isna(review) or str(review).strip() == "":
        return pd.Series([0, "Neutral"])

    scores = analyzer.polarity_scores(str(review))
    compound = scores["compound"]

    if compound >= 0.05:
        sentiment = "Positive"
    elif compound <= -0.05:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

    return pd.Series([compound, sentiment])

# 4. Apply sentiment analysis
df[["sentiment_score", "sentiment"]] = df["review_text"].apply(
    analyse_sentiment
)

# 5. Display sentiment counts
print("\nOverall Sentiment Distribution:")
print(df["sentiment"].value_counts())

# 6. Compare sentiment across brands
print("\nSentiment by Brand:")
print(pd.crosstab(df["brand_name"], df["sentiment"]))

# 7. Save the results
df.to_csv("sentiment_analysis_results.csv", index=False)

print("\nSentiment analysis completed successfully!")
print("Results saved as sentiment_analysis_results.csv")

