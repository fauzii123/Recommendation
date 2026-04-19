import joblib
from pathlib import Path
from app.services.preprocessing import clean_text

BASE_DIR = Path(__file__).resolve().parents[3]
MODEL_DIR = BASE_DIR / "saved_models"

try:
    model = joblib.load(MODEL_DIR / "age_lr_model.pkl")
    vectorizer = joblib.load(MODEL_DIR / "age_tfidf.pkl")
except Exception as e:
    model = None
    vectorizer = None
    print(f"❌ Gagal load model age: {e}")

AGE_RANGE = {
    "Silent": (81, 98),
    "Boomers": (62, 80),
    "Gen X": (46, 61),
    "Milenial": (30, 45),
    "Gen Z": (14, 29),
    "Gen Alpha": (0, 13)
}

def predict_age(comment: str):

    if not comment or not comment.strip():
        return {"error": "Comment kosong"}

    if model is None or vectorizer is None:
        return {"error": "Model age tidak tersedia"}

    try:
        text = clean_text(str(comment))

        X = vectorizer.transform([text])
        pred = model.predict(X)[0]
        proba = model.predict_proba(X)[0]

        confidence = round(float(max(proba)), 3)

        # fallback jika label tidak dikenal
        age_range = AGE_RANGE.get(pred, (0, 0))

        age_min, age_max = age_range
        age_range_str = f"{age_min}-{age_max}"

        return {
            "comment": comment,
            "cleaned": text,
            "age_label": pred,
            "age_estimation": age_range_str,
            "confidence": confidence
        }

    except Exception as e:
        return {"error": str(e)}