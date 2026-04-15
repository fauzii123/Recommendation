import joblib
from pathlib import Path

from ...preprocessing import clean_text


BASE_DIR = Path(__file__).resolve().parents[3]
MODEL_DIR = BASE_DIR / "saved_models"


class AgeLogisticModel:
    def __init__(self):
        self.model = joblib.load(MODEL_DIR / "age_lr_model.pkl")
        self.vectorizer = joblib.load(MODEL_DIR / "age_tfidf.pkl")

    def predict(self, name, comment):

        combined = clean_text(str(name)) + " " + clean_text(str(comment))

        X = self.vectorizer.transform([combined])

        label = self.model.predict(X)[0]
        confidence = max(self.model.predict_proba(X)[0])

        return label, round(confidence, 3)
