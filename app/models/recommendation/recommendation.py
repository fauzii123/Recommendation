from app.services.postgresql import get_dataframe
from app.models.recommendation.preprocessing import clean_data
from app.models.recommendation.feature_engineering import generate_features
from app.models.recommendation.trending_score import calculate_trending_score
from app.models.recommendation.hashtag_recommendation import get_top_hashtags
from app.models.recommendation.best_time_recommendation import get_best_posting_time
from app.models.recommendation.smart_recommendation import generate_recommendation
from app.models.recommendation.save_result import save_to_csv

import pandas as pd

# agar tampilan terminal lebih rapi
pd.set_option('display.max_colwidth', 60)

# =========================
# LOAD DATA
# =========================
query = """

SELECT
    p.post_id,
    p.caption,
    p.hashtag,
    p.view,
    p.likes,
    p.share,
    p.post_created_at,

    COUNT(c.comment_id) AS comments

FROM app.tiktok_posts p

LEFT JOIN app.tiktok_comments c
ON p.post_id = c.post_id

GROUP BY
    p.post_id,
    p.caption,
    p.hashtag,
    p.view,
    p.likes,
    p.share,
    p.post_created_at

"""

df = get_dataframe(query)

print("Data loaded:", len(df))

# =========================
# CLEANING
# =========================
df = clean_data(df)
print("Cleaning selesai")

# =========================
# FEATURE ENGINEERING
# =========================
df = generate_features(df)
print("Feature engineering selesai")

# =========================
# TRENDING SCORE
# =========================
df = calculate_trending_score(df)
print("Trending score selesai")

# =========================
# SORTING
# =========================
df = df.sort_values(
    by="trending_score",
    ascending=False
)

# buat ranking
df["ranking"] = range(1, len(df) + 1)

# =========================
# TOP HASHTAGS
# =========================
hashtags = get_top_hashtags(platform="tiktok")

print("\nTop Hashtags:")
print(hashtags)

# =========================
# BEST TIME
# =========================
best_time = get_best_posting_time(df)

print("\nBest Posting Time:")
print(best_time)

# =========================
# AI RECOMMENDATION
# =========================
df = generate_recommendation(df)

print("\nRecommendation selesai")

# =========================
# TOP 3 VIDEO TRENDING
# =========================
top_3 = df.head(3)

print("\nTOP 3 VIDEO TRENDING:\n")

print(
    top_3[
        [
            "ranking",
            "caption",
            "trending_score",
            "ai_recommendation"
        ]
    ]
)

# =========================
# SAVE RESULT
# =========================
save_to_csv(df)

print("\nResult saved")