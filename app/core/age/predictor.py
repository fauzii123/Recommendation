import joblib
from pathlib import Path

from app.services.preprocessing import clean_text

BASE_DIR = Path(__file__).resolve().parents[3]

MODEL_DIR = BASE_DIR / "saved_models"

model = joblib.load(MODEL_DIR / "age_lr_model.pkl")
vectorizer = joblib.load(MODEL_DIR / "age_tfidf.pkl")


def predict_age(name: str, comment: str):
    if not name or not name.strip():
        return {"error": "Nama kosong"}

    if not comment or not comment.strip():
        return {"error": "Comment kosong"}

    # preprocessing (sama seperti saat training)
    combined = clean_text(str(name)) + " " + clean_text(str(comment))

    X = vectorizer.transform([combined])

    pred = model.predict(X)[0]
    proba = model.predict_proba(X)[0]

    confidence = round(max(proba), 3)

    return {
        "name": name,
        "comment": comment,
        "combined": combined,
        "age_prediction": pred,
        "confidence": confidence
    }