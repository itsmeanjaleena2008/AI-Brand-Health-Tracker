
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Step 1: Load manually labelled data
df = pd.read_csv("manual_validation_sample.csv")

# Step 2: Clean sentiment labels
df["sentiment"] = df["sentiment"].astype(str).str.strip().str.title()
df["manual_sentiment"] = (
    df["manual_sentiment"].astype(str).str.strip().str.title()
)

labels = ["Positive", "Negative", "Neutral"]

# Step 3: Keep valid labels only
df = df[
    df["sentiment"].isin(labels) &
    df["manual_sentiment"].isin(labels)
].copy()

if len(df) == 0:
    raise ValueError("No valid labelled reviews found.")

print("Valid reviews:", len(df))

# Step 4: Create confusion matrix
cm = pd.crosstab(
    df["manual_sentiment"],
    df["sentiment"]
).reindex(
    index=labels,
    columns=labels,
    fill_value=0
)

# Step 5: Calculate metrics manually
total = len(df)
correct = sum(df["sentiment"] == df["manual_sentiment"])
accuracy = correct / total

print("\nSENTIMENT VALIDATION RESULTS")
print("----------------------------")
print(f"Accuracy: {accuracy:.4f}")
print(f"Accuracy: {accuracy * 100:.2f}%")

results = []

for label in labels:
    tp = cm.loc[label, label]
    fp = cm[label].sum() - tp
    fn = cm.loc[label].sum() - tp

    precision = tp / (tp + fp) if tp + fp else 0
    recall = tp / (tp + fn) if tp + fn else 0
    f1 = (
        2 * precision * recall / (precision + recall)
        if precision + recall else 0
    )

    results.append({
        "Sentiment": label,
        "Precision": precision,
        "Recall": recall,
        "F1-score": f1
    })

metrics = pd.DataFrame(results)

print("\nCLASSIFICATION REPORT")
print(metrics.round(4).to_string(index=False))

# Step 6: Calculate macro averages
print("\nMACRO AVERAGES")
print("Precision:", round(metrics["Precision"].mean(), 4))
print("Recall:", round(metrics["Recall"].mean(), 4))
print("F1-score:", round(metrics["F1-score"].mean(), 4))

# Step 7: Save report
with open("validation_report.txt", "w") as file:
    file.write("VADER SENTIMENT VALIDATION REPORT\n")
    file.write(f"Valid reviews: {total}\n")
    file.write(f"Accuracy: {accuracy * 100:.2f}%\n\n")
    file.write(metrics.round(4).to_string(index=False))
    file.write("\n\nMacro averages:\n")
    file.write(f"Precision: {metrics['Precision'].mean():.4f}\n")
    file.write(f"Recall: {metrics['Recall'].mean():.4f}\n")
    file.write(f"F1-score: {metrics['F1-score'].mean():.4f}\n")

# Step 8: Generate confusion matrix image
plt.figure(figsize=(8, 6))

sns.heatmap(
    cm,
    annot=True,
    fmt="d",
    cmap="Blues",
    xticklabels=labels,
    yticklabels=labels
)

plt.title("VADER Sentiment Validation")
plt.xlabel("VADER Predicted Sentiment")
plt.ylabel("Manual Sentiment")
plt.tight_layout()

plt.savefig("sentiment_confusion_matrix.png", dpi=300)
plt.close()

print("\nValidation completed successfully!")
print("Generated:")
print("1. validation_report.txt")
print("2. sentiment_confusion_matrix.png")

