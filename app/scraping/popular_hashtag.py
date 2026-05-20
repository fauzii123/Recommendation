import asyncio
from TikTokApi import TikTokApi
import re
from collections import defaultdict
from datetime import datetime

from app.services.mongodb import get_database

# ========================
# CONFIG
# ========================
TRENDING_LIMIT = 50
HASHTAG_SEEDS = ["fyp", "viral", "foryou", "indonesia"]
HASHTAG_LIMIT = 30

# ========================
# UTILS
# ========================
def extract_hashtags(text):
    return re.findall(r"#\w+", text.lower()) if text else []

def calculate_score(stats):
    return (
        stats.get("playCount", 0) * 0.5 +
        stats.get("diggCount", 0) * 0.3 +
        stats.get("shareCount", 0) * 0.2
    )

# ========================
# SCRAPE TRENDING
# ========================
async def scrape_trending(api, hashtag_scores):
    print("[+] Ambil dari TRENDING...")

    try:
        async for video in api.trending.videos(count=TRENDING_LIMIT):
            data = video.as_dict
            stats = data.get("stats", {})

            hashtags = extract_hashtags(data.get("desc", ""))
            score = calculate_score(stats)

            for tag in hashtags:
                hashtag_scores[tag] += score

    except Exception as e:
        print("Error trending:", e)

# ========================
# SCRAPE HASHTAG SEED
# ========================
async def scrape_hashtags(api, hashtag_scores):
    print("[+] Ambil dari HASHTAG SEED...")

    for seed in HASHTAG_SEEDS:
        print(f"  - #{seed}")

        try:
            tag = api.hashtag(name=seed)

            async for video in tag.videos(count=HASHTAG_LIMIT):
                data = video.as_dict
                stats = data.get("stats", {})

                hashtags = extract_hashtags(data.get("desc", ""))
                score = calculate_score(stats)

                for tag in hashtags:
                    hashtag_scores[tag] += score

        except Exception as e:
            print(f"Error hashtag {seed}:", e)

# ========================
# MAIN LOGIC
# ========================
async def main():
    print("START SCRAPING POPULAR HASHTAG...\n")

    hashtag_scores = defaultdict(float)

    async with TikTokApi() as api:
        await api.create_sessions(
            num_sessions=1,
            sleep_after=5,
            headless=False
        )

        await scrape_trending(api, hashtag_scores)
        await scrape_hashtags(api, hashtag_scores)

    # ========================
    # SORTING
    # ========================
    sorted_tags = sorted(
        hashtag_scores.items(),
        key=lambda x: x[1],
        reverse=True
    )

    top_20 = sorted_tags[:20]

    # ========================
    # FORMAT DATA
    # ========================
    formatted_result = [
        {
            "rank": i,
            "hashtag": tag,
            "score": round(score, 2)
        }
        for i, (tag, score) in enumerate(top_20, start=1)
    ]

    # ========================
    # SIMPAN KE MONGODB
    # ========================
    db = get_database()
    collection = db["tiktok_top_hashtags"]

    # optional: hapus data lama biar tidak numpuk
    collection.delete_many({"platform": "tiktok"})

    collection.insert_one({
        "platform": "tiktok",
        "data": formatted_result,
        "total_unique_hashtag": len(hashtag_scores),
        "created_at": datetime.now()
    })

    print("\n TOP HASHTAG BERHASIL DISIMPAN KE MONGODB")

# ========================
# RUN
# ========================
if __name__ == "__main__":
    asyncio.run(main())