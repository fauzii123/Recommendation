import re
from transformers import pipeline

# ========================
# LOAD MODEL
# ========================
classifier = pipeline(
    "sentiment-analysis",
    model="w11wo/indonesian-roberta-base-sentiment-classifier"
)

def preprocess(text: str) -> str:
    return text.strip()

def predict_sentiment(text: str):
    if not text or not text.strip():
        return {"error": "Text kosong"}

    clean_text = preprocess(text)

    try:
        result = classifier(clean_text[:512])[0]

        label = result["label"]
        confidence = round(result["score"], 3)

    except Exception as e:
        return {
            "error": f"Gagal prediksi: {str(e)}"
        }

    return {
        "text": text,
        "label": label,
        "confidence": confidence
    }