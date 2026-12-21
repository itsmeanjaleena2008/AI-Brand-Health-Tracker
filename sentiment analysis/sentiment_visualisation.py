

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# 1. File locations
BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "sentiment_analysis_results.csv"
OUTPUT_FILE = BASE_DIR / "sentiment_visualisation.png"

# 2. Load data
df = pd.read_csv(INPUT_FILE, low_memory=False)

print("Sentiment data loaded successfully!")
print("Total reviews:", len(df))

# 3. Set graph style
sns.set_theme(style="whitegrid")

sentiment_order = ["Positive", "Neutral", "Negative"]

# 4. Create one figure with four graphs
fig, axes = plt.subplots(2, 2, figsize=(16, 11))

# Graph 1: Overall sentiment distribution
sns.countplot(
    data=df,
    x="sentiment",
    order=sentiment_order,
    ax=axes[0, 0]
)
axes[0, 0].set_title("Overall Sentiment Distribution")
axes[0, 0].set_xlabel("Sentiment")
axes[0, 0].set_ylabel("Number of Reviews")

# Graph 2: Overall sentiment percentage
percentage = (
    df["sentiment"].value_counts(normalize=True)
    .reindex(sentiment_order, fill_value=0) * 100
)

axes[0, 1].pie(
    percentage,
    labels=percentage.index,
    autopct="%1.1f%%",
    startangle=90
)
axes[0, 1].set_title("Overall Sentiment Percentage")

# Graph 3: Sentiment comparison by brand
sns.countplot(
    data=df,
    x="brand_name",
    hue="sentiment",
    order=sorted(df["brand_name"].dropna().unique()),
    hue_order=sentiment_order,
    ax=axes[1, 0]
)
axes[1, 0].set_title("Sentiment Comparison Across Brands")
axes[1, 0].set_xlabel("Skincare Brand")
axes[1, 0].set_ylabel("Number of Reviews")
axes[1, 0].tick_params(axis="x", rotation=30)
axes[1, 0].legend(title="Sentiment")

# Graph 4: Positive sentiment percentage by brand
brand_percentage = pd.crosstab(
    df["brand_name"],
    df["sentiment"],
    normalize="index"
) * 100

brand_percentage = brand_percentage.reindex(
    columns=sentiment_order,
    fill_value=0
)

brand_percentage["Positive"].sort_values().plot(
    kind="bar",
    ax=axes[1, 1]
)

axes[1, 1].set_title("Positive Sentiment Percentage by Brand")
axes[1, 1].set_xlabel("Skincare Brand")
axes[1, 1].set_ylabel("Positive Reviews (%)")
axes[1, 1].tick_params(axis="x", rotation=30)

# 5. Save everything in ONE PNG file
plt.suptitle(
    "Sentiment Analysis of Six Skincare Brands",
    fontsize=17,
    fontweight="bold"
)

plt.tight_layout()
plt.savefig(OUTPUT_FILE, dpi=300, bbox_inches="tight")
plt.show()

print("\nSentiment visualisation completed!")
print("Saved as:", OUTPUT_FILE)
