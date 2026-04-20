import pandas as pd
from app.models.recomendation.engagement_model import EngagementModel

class RecommendationService:

    def __init__(self, df):
        self.df = df
        self.model = EngagementModel()
        self.model.load()

    # =========================
    # 1. WAKTU POSTING
    # =========================
    def best_posting_time(self):
        results = {}

        for hour in range(24):
            prob = self.model.predict_proba([hour, 1, 1])
            results[hour] = prob

        best_hour = max(results, key=results.get)

        return {
            "title": "Optimalkan Waktu Posting",
            "description": f"Waktu terbaik untuk posting adalah pukul {best_hour}:00"
        }

    # =========================
    # 2. FORMAT KONTEN
    # =========================
    def content_type_recommendation(self):
        video_avg = self.df[self.df["is_video"] == 1]["engagement"].mean()
        image_avg = self.df[self.df["is_video"] == 0]["engagement"].mean()

        if video_avg > image_avg:
            return {
                "title": "Gunakan Format Video Pendek",
                "description": "Video memiliki engagement lebih tinggi dibanding gambar"
            }
        else:
            return {
                "title": "Gunakan Gambar",
                "description": "Gambar memiliki performa lebih baik"
            }

    # =========================
    # 3. CTA
    # =========================
    def cta_recommendation(self):
        cta_avg = self.df[self.df["has_cta"] == 1]["engagement"].mean()
        no_cta_avg = self.df[self.df["has_cta"] == 0]["engagement"].mean()

        if cta_avg > no_cta_avg:
            return {
                "title": "Tambahkan Call-to-Action",
                "description": "Post dengan CTA memiliki engagement lebih tinggi"
            }
        else:
            return {
                "title": "CTA Tidak Terlalu Berpengaruh",
                "description": "Tidak ada perbedaan signifikan"
            }

    # =========================
    # MAIN FUNCTION
    # =========================
    def generate_all(self):
        return [
            self.best_posting_time(),
            self.content_type_recommendation(),
            self.cta_recommendation()
        ]