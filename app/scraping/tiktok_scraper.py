import asyncio
from TikTokApi import TikTokApi
import pandas as pd
from datetime import datetime
import csv
import re
import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))
from app.services.mongodb import get_database

USERNAME = "akudimanamana1"
VIDEO_LIMIT = 30
COMMENT_LIMIT = 20
BASE_DIR = os.getcwd()

OUTPUT_DIR = os.path.join(BASE_DIR, "storage", "tiktok")
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "tiktok_data.csv")

os.makedirs(OUTPUT_DIR, exist_ok=True)

def extract_hashtags(text):
    if not text:
        return ""
    return " ".join(re.findall(r"#\w+", text))

def clean_text(text):
    if not text:
        return ""
    return text.replace("\n", " ").replace("\r", " ").strip()

async def main():

    db = get_database()
    collection = db["raw_tiktok_posts"]

    async with TikTokApi() as api:

        await api.create_sessions(
            num_sessions=1,
            sleep_after=3,
            headless=False
        )

        user = api.user(username=USERNAME)

        user_info = await user.info()
        followers = user_info.get("userInfo", {}).get("stats", {}).get("followerCount", 0)

        rows = []

        async for video in user.videos(count=VIDEO_LIMIT):

            data = video.as_dict
            stats = data.get("stats", {})

            post_id = data.get("id")
            caption = clean_text(data.get("desc", ""))
            hashtags = extract_hashtags(caption)

            created = data.get("createTime")
            post_created_at = (
                datetime.fromtimestamp(created).strftime("%Y-%m-%d %H:%M:%S")
                if isinstance(created, int)
                else None
            )

            try:
                async for comment in video.comments(count=COMMENT_LIMIT):

                    c = comment.as_dict
                    comment_text = clean_text(c.get("text", ""))
                    comment_time = c.get("create_time")

                    comment_created_at = (
                        datetime.fromtimestamp(comment_time).strftime("%Y-%m-%d %H:%M:%S")
                        if isinstance(comment_time, int)
                        else None
                    )

                    rows.append({
                        "post_id": post_id,
                        "username": USERNAME,
                        "followers": followers,
                        "caption": caption,
                        "hashtag": hashtags,
                        "file_url": None,
                        "view": stats.get("playCount", 0),
                        "likes": stats.get("diggCount", 0),
                        "bookmark": 0,
                        "share": stats.get("shareCount", 0),
                        "post_created_at": post_created_at,

                        "name": c.get("user", {}).get("nickname", ""),
                        "comment": comment_text,
                        "like": c.get("digg_count", 0),
                        "reply": c.get("reply_comment_total", 0),
                        "comment_created_at": comment_created_at,

                        "sentiment_result": None
                    })

            except Exception:
                rows.append({
                    "post_id": post_id,
                    "username": USERNAME,
                    "followers": followers,
                    "caption": caption,
                    "hashtag": hashtags,
                    "file_url": None,
                    "view": stats.get("playCount", 0),
                    "likes": stats.get("diggCount", 0),
                    "bookmark": 0,
                    "share": stats.get("shareCount", 0),
                    "post_created_at": post_created_at,

                    "name": None,
                    "comment": None,
                    "like": 0,
                    "reply": 0,
                    "comment_created_at": None,

                    "sentiment_result": None
                })

        if rows:
            mongo_docs = [
                {
                    "platform": "tiktok",
                    "raw_data": row,
                    "scraped_at": datetime.now(),
                    "status": "RAW"
                }
                for row in rows
            ]

            collection.insert_many(mongo_docs)

        df = pd.DataFrame(rows)

        df.to_csv(
            OUTPUT_FILE,
            index=False,
            encoding="utf-8-sig",
            sep=";",
            quoting=csv.QUOTE_ALL,
            lineterminator="\n"
        )

        print("✅ TOTAL ROW:", len(df))
        print("✅ CSV:", OUTPUT_FILE)
        print("✅ SELESAI")

if __name__ == "__main__":
    asyncio.run(main())