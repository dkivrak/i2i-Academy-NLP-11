import os
import re
import string

import pandas as pd
from textblob import TextBlob


DATASET_PATH = "data/IMDB Dataset.csv"
OUTPUT_DIR = "output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "sentiment_results.csv")


def clean_text(text):
    """
    Cleans raw review text by lowercasing, removing HTML tags,
    punctuation, numbers, extra spaces, and common stop words.
    """
    if not isinstance(text, str):
        return ""

    # Convert to lowercase
    text = text.lower()

    # Remove HTML tags such as <br />
    text = re.sub(r"<.*?>", " ", text)

    # Remove punctuation
    text = text.translate(str.maketrans("", "", string.punctuation))

    # Remove numbers
    text = re.sub(r"\d+", " ", text)

    # Remove extra spaces
    text = re.sub(r"\s+", " ", text).strip()

    # Basic stop words list
    stop_words = {
        "a", "an", "the", "and", "or", "but", "if", "while", "is", "am", "are",
        "was", "were", "be", "been", "being", "to", "of", "in", "on", "for",
        "with", "as", "by", "at", "from", "this", "that", "these", "those",
        "it", "its", "i", "you", "he", "she", "we", "they", "them", "his",
        "her", "our", "your", "my", "me", "so", "very", "can", "could",
        "should", "would", "will", "just", "about", "into", "than", "then"
    }

    words = text.split()
    filtered_words = [word for word in words if word not in stop_words]

    return " ".join(filtered_words)


def calculate_sentiment_score(text):
    """
    Calculates sentiment polarity using TextBlob.
    Polarity score ranges from -1 to 1.
    -1 means very negative, 1 means very positive.
    """
    return TextBlob(text).sentiment.polarity


def classify_sentiment(score):
    """
    Converts sentiment polarity score into a readable label.
    """
    if score > 0.1:
        return "Positive"
    elif score < -0.1:
        return "Negative"
    else:
        return "Neutral"


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    print("Loading dataset...")

    try:
        df = pd.read_csv(DATASET_PATH)
    except FileNotFoundError:
        print(f"Dataset not found: {DATASET_PATH}")
        print("Please place the IMDB Dataset.csv file inside the data folder.")
        return

    print("Dataset loaded successfully.")
    print(f"Total rows: {len(df)}")
    print(f"Columns: {list(df.columns)}")

    if "review" not in df.columns:
        print("Error: The dataset must contain a 'review' column.")
        return

    # Remove empty review rows
    df = df.dropna(subset=["review"])

    print("Cleaning text data...")
    df["cleaned_review"] = df["review"].apply(clean_text)

    print("Calculating sentiment scores...")
    df["sentiment_score"] = df["cleaned_review"].apply(calculate_sentiment_score)

    print("Creating sentiment labels...")
    df["predicted_sentiment"] = df["sentiment_score"].apply(classify_sentiment)

    print("\nFinal Sentiment Statistics:")
    sentiment_counts = df["predicted_sentiment"].value_counts()
    print(sentiment_counts)

    print("\nSentiment Percentages:")
    sentiment_percentages = df["predicted_sentiment"].value_counts(normalize=True) * 100
    print(sentiment_percentages.round(2).astype(str) + "%")

    df.to_csv(OUTPUT_PATH, index=False)

    print(f"\nAnalysis completed successfully.")
    print(f"Results saved to: {OUTPUT_PATH}")

    print("\nSample Results:")
    print(df[["review", "cleaned_review", "sentiment_score", "predicted_sentiment"]].head())


if __name__ == "__main__":
    main()