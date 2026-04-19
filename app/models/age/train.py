import os
import pandas as pd
import joblib
from collections import Counter
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score

from imblearn.over_sampling import RandomOverSampler

# ========================
# LOAD DATA
# ========================
BASE_DIR = Path(__file__).resolve().parents[3]
DATA_PATH = BASE_DIR / "storage/age/age_dataset.csv"
MODEL_DIR = BASE_DIR / "saved_models"

os.makedirs(MODEL_DIR, exist_ok=True)

print("Loading dataset...")
df = pd.read_csv(DATA_PATH)

if df.empty:
    print("Dataset kosong!")
    exit()

# ========================
# CLEANING
# ========================
df = df.dropna()
df = df.drop_duplicates(subset=["comment"])

def clean_text(text):
    return str(text).lower().strip()

df["comment"] = df["comment"].apply(clean_text)

X = df["comment"]
y = df["age_estimation"]

print("\nDistribusi sebelum balancing:")
print(Counter(y))

# ========================
# TF-IDF
# ========================
tfidf = TfidfVectorizer(
    max_features=5000,
    ngram_range=(1,2),
    min_df=2
)

X_vec = tfidf.fit_transform(X)

# ========================
# SPLIT
# ========================
X_train, X_test, y_train, y_test = train_test_split(
    X_vec,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# ========================
# BALANCING
# ========================
ros = RandomOverSampler(random_state=42)
X_train, y_train = ros.fit_resample(X_train, y_train)

print("\nDistribusi setelah balancing:")
print(Counter(y_train))

# ========================
# MODEL
# ========================
model = LogisticRegression(
    max_iter=2000,
    multi_class="multinomial"
)

model.fit(X_train, y_train)

# ========================
# EVALUATION
# ========================
y_pred = model.predict(X_test)

print("\n===== AGE MODEL EVALUATION =====")
print("Accuracy:", round(accuracy_score(y_test, y_pred), 4))
print(classification_report(y_test, y_pred))

# ========================
# SAVE
# ========================
joblib.dump(model, MODEL_DIR / "age_lr_model.pkl")
joblib.dump(tfidf, MODEL_DIR / "age_tfidf.pkl")

print("\nModel age berhasil disimpan!")