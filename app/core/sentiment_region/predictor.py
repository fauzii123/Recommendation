from app.core.sentiment.predictor import predict_sentiment
from app.core.region.predictor import predict_region

def predict_all(text: str):
    if not text or not text.strip():
        return {"error": "Text kosong"}

    sentiment = predict_sentiment(text)
    region = predict_region(text)

    if "error" in sentiment:
        return sentiment

    if "error" in region:
        return region

    return {
        "text": text,
        "label": sentiment["label"],
        "confidence": sentiment["confidence"],
        "language_code": region["language_code"],
        "language": region["language"]
    }