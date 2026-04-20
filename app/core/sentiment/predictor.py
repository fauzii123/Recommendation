import re
from transformers import pipeline, AutoTokenizer

MODEL_NAME = "w11wo/indonesian-roberta-base-sentiment-classifier"

classifier = pipeline(
    "sentiment-analysis",
    model=MODEL_NAME
)

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

def preprocess(text: str) -> str:
    return text.strip()

def truncate_text(text: str, max_tokens=512):
    tokens = tokenizer.encode(
        text,
        truncation=True,
        max_length=max_tokens
    )
    return tokenizer.decode(tokens, skip_special_tokens=True)

def predict_sentiment(text: str):
    if not text or not text.strip():
        return {"error": "Text kosong"}

    try:
        clean_text = preprocess(text)
        clean_text = truncate_text(clean_text)
        result = classifier(clean_text)[0]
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