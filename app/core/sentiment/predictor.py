from app.models.sentiment.indobert import IndoBERTModel

model = IndoBERTModel()

def preprocess(text: str) -> str:
    return text.strip()

def predict_sentiment(text: str):
    if not text or not text.strip():
        return {
            "error": "Text kosong"
        }

    clean_text = preprocess(text)

    label, confidence = model.predict(clean_text)

    return {
        "text": text,
        "label": label,
        "confidence": confidence
    }