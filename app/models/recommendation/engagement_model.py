import pandas as pd
from sklearn.linear_model import LogisticRegression
import joblib
import os

MODEL_PATH = "app/saved_models/engagement_model.pkl"

class EngagementModel:
    def __init__(self):
        self.model = LogisticRegression()

    def train(self, df):
        # Feature
        X = df[["hour", "is_video", "has_cta"]]

        # Target (1 = high engagement, 0 = low)
        y = df["high_engagement"]

        self.model.fit(X, y)

        # save model
        os.makedirs("app/saved_models", exist_ok=True)
        joblib.dump(self.model, MODEL_PATH)

    def load(self):
        self.model = joblib.load(MODEL_PATH)

    def predict_proba(self, data):
        return self.model.predict_proba([data])[0][1]