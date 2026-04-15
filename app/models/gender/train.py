import pandas as pd
import joblib
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report

print("Loading dataset...")

BASE_DIR = Path(__file__).resolve().parents[5]

DATA_PATH = BASE_DIR / "storage/app/raw/gender/gender_dataset.csv"
MODEL_DIR = BASE_DIR / "storage/python/saved_models"

MODEL_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA_PATH)

X = df["name"]
y = df["gender"]

vectorizer = TfidfVectorizer(
    analyzer='char',
    ngram_range=(2, 3)
)

X_vectorized = vectorizer.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(
    X_vectorized, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
print(classification_report(y_test, y_pred))

joblib.dump(model, MODEL_DIR / "gender_lr_model.pkl")
joblib.dump(vectorizer, MODEL_DIR / "gender_tfidf.pkl")

print("Model gender berhasil disimpan!")