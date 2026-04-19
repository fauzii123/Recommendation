import joblib
from pathlib import Path

# ========================
# LOAD MODEL
# ========================
BASE_DIR = Path(__file__).resolve().parents[3]
MODEL_DIR = BASE_DIR / "saved_models"

class AgeLogisticModel:
    def __init__(self):
        self.model = joblib.load(MODEL_DIR / "age_lr_model.pkl")
        self.vectorizer = joblib.load(MODEL_DIR / "age_tfidf.pkl")

    def clean_text(self, text):
        return str(text).lower().strip()

    def predict(self, comment):

        text = self.clean_text(comment)

        X = self.vectorizer.transform([text])

        label = self.model.predict(X)[0]
        confidence = max(self.model.predict_proba(X)[0])

        return label, round(confidence, 3)