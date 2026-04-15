from transformers import pipeline

class IndoBERTModel:
    def __init__(self):
        self.model = pipeline(
            "sentiment-analysis",
            model="w11wo/indonesian-roberta-base-sentiment-classifier"
        )

    def predict(self, text):
        result = self.model(text[:512])[0]
        return result["label"], round(result["score"], 3)
