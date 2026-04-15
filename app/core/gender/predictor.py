import joblib
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[3]

MODEL_DIR = BASE_DIR / "saved_models"

model = joblib.load(MODEL_DIR / "gender_lr_model.pkl")
vectorizer = joblib.load(MODEL_DIR / "gender_tfidf.pkl")


def preprocess(name: str) -> str:
    return name.strip().lower()


def predict_gender(name: str):
    if not name or not name.strip():
        return {
            "error": "Nama kosong"
        }

    clean_name = preprocess(name)

    X = vectorizer.transform([clean_name])
    pred = model.predict(X)[0]
    proba = model.predict_proba(X)[0]

    confidence = round(max(proba), 3)

    return {
        "name": name,
        "clean_name": clean_name,
        "gender": pred,
        "confidence": confidence
    }