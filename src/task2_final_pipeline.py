import pandas as pd
import nltk
from nltk.corpus import stopwords
from nltk.sentiment import SentimentIntensityAnalyzer
from sklearn.feature_extraction.text import TfidfVectorizer
import re
import os

# -----------------------------
# DOWNLOAD NLTK RESOURCES
# -----------------------------
nltk.download("stopwords")
nltk.download("vader_lexicon")

# -----------------------------
# LOAD DATA
# -----------------------------
df = pd.read_csv("data/processed/reviews_processed.csv")  # ✅ Change only if your filename is different

print("\n✅ Columns in dataset:\n", df.columns)

# -----------------------------
# FILTER ONLY REQUIRED BANKS
# -----------------------------
df = df[df["bank_name"].isin([
    "Commercial Bank of Ethiopia",
    "Bank of Abyssinia",
    "Dashen Bank"
])]

# -----------------------------
# CLEAN TEXT
# -----------------------------
stop_words = set(stopwords.words("english"))

def clean_text(text):
    text = str(text).lower()
    text = re.sub(r"[^a-z\s]", "", text)
    tokens = text.split()
    tokens = [word for word in tokens if word not in stop_words]
    return " ".join(tokens)

df["clean_review"] = df["review_text"].apply(clean_text)

# -----------------------------
# SENTIMENT ANALYSIS (VADER)
# -----------------------------
sia = SentimentIntensityAnalyzer()

def get_sentiment(text):
    score = sia.polarity_scores(text)["compound"]
    if score >= 0.05:
        return "positive", score
    elif score <= -0.05:
        return "negative", score
    else:
        return "neutral", score

df[["sentiment", "sentiment_score"]] = df["clean_review"].apply(
    lambda x: pd.Series(get_sentiment(x))
)

# -----------------------------
# KEYWORD EXTRACTION (TF-IDF)
# -----------------------------
tfidf = TfidfVectorizer(max_features=10)
tfidf_matrix = tfidf.fit_transform(df["clean_review"])
keywords = tfidf.get_feature_names_out()

df["themes"] = [", ".join(keywords)] * len(df)

# -----------------------------
# SAVE FINAL FILE
# -----------------------------
os.makedirs("data/processed", exist_ok=True)

df_final = df[[
    "review_id",
    "review_text",
    "bank_name",
    "sentiment",
    "sentiment_score",
    "themes"
]]

df_final.to_csv("data/processed/task2_sentiment_output.csv", index=False)

print("\n✅ SENTIMENT + THEMES SAVED TO:")
print("data/processed/task2_sentiment_output.csv")
