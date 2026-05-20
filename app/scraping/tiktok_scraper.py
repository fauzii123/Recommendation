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

# ========================
# CONFIG
# ========================
USERNAME = "deenjasim"
VIDEO_LIMIT = 50
COMMENT_LIMIT = 20

BASE_DIR = os.getcwd()

OUTPUT_DIR = os.path.join(BASE_DIR, "storage", "tiktok")

# CSV LAMA (tetap ada)
OUTPUT_FILE = os.path.join(
    OUTPUT_DIR,
    "tiktok_data.csv"
)

# CSV BARU UNTUK TRENDING
POST_OUTPUT_FILE = os.path.join(
    OUTPUT_DIR,
    "tiktok_posts.csv"
)

os.makedirs(OUTPUT_DIR, exist_ok=True)

# ========================
# UTILS
# ========================
def extract_hashtags(text):

    if not text:
        return ""

    return " ".join(re.findall(r"#\w+", text))


def clean_text(text):

    if not text:
        return ""

    return (
        text
        .replace("\n", " ")
        .replace("\r", " ")
        .strip()
    )


# ========================
# MAIN
# ========================
async def main():

    db = get_database()

    collection = db["raw_tiktok_posts"]

    async with TikTokApi() as api:

        await api.create_sessions(
            num_sessions=2,
            sleep_after=5,
            headless=False
        )

        user = api.user(username=USERNAME)

        print("\nSTART SCRAPING TIKTOK")
        print(f"USERNAME : @{USERNAME}")

        # ========================
        # USER INFO
        # ========================
        user_info = await user.info()

        followers = (
            user_info
            .get("userInfo", {})
            .get("stats", {})
            .get("followerCount", 0)
        )

        # ========================
        # STORAGE
        # ========================
        rows = []

        # KHUSUS TRENDING SCORE
        posts_rows = []

        # ========================
        # LOOP VIDEO
        # ========================
        async for video in user.videos(count=VIDEO_LIMIT):

            try:

                data = video.as_dict

                stats = data.get("stats", {})

                post_id = data.get("id")

                caption = clean_text(
                    data.get("desc", "")
                )

                hashtags = extract_hashtags(
                    caption
                )

                created = data.get("createTime")

                post_created_at = (
                    datetime
                    .fromtimestamp(created)
                    .strftime("%Y-%m-%d %H:%M:%S")
                    if isinstance(created, int)
                    else None
                )

                # ========================
                # INSERT POST DATA
                # ========================
                posts_rows.append({

                    "post_id": post_id,
                    "username": USERNAME,
                    "followers": followers,
                    "caption": caption,
                    "hashtag": hashtags,
                    "views": stats.get("playCount", 0),
                    "likes": stats.get("diggCount", 0),
                    "comments": stats.get("commentCount", 0),
                    "shares": stats.get("shareCount", 0),
                    "bookmark": 0,
                    "post_created_at": post_created_at
                })

                # ========================
                # FLAG COMMENT
                # ========================
                has_comment = False

                # ========================
                # AMBIL COMMENT
                # ========================
                try:

                    async for comment in video.comments(
                        count=COMMENT_LIMIT
                    ):

                        has_comment = True

                        c = comment.as_dict

                        comment_id = (
                            c.get("cid")
                            or c.get("id")
                        )

                        # skip jika comment id kosong
                        if not comment_id:
                            continue

                        comment_text = clean_text(
                            c.get("text", "")
                        )

                        comment_time = c.get(
                            "create_time"
                        )

                        comment_created_at = (
                            datetime
                            .fromtimestamp(comment_time)
                            .strftime("%Y-%m-%d %H:%M:%S")
                            if isinstance(comment_time, int)
                            else None
                        )

                        # ========================
                        # INSERT ROW COMMENT
                        # ========================
                        rows.append({

                            # ========================
                            # COMMENT
                            # ========================
                            "comment_id": comment_id,
                            "name": c.get(
                                "user",
                                {}
                            ).get(
                                "nickname",
                                ""
                            ),
                            "comment": comment_text,
                            "like": c.get(
                                "digg_count",
                                0
                            ),
                            "reply": c.get(
                                "reply_comment_total",
                                0
                            ),
                            "comment_created_at": comment_created_at,

                            # ========================
                            # VIDEO
                            # ========================
                            "post_id": post_id,
                            "username": USERNAME,
                            "followers": followers,
                            "caption": caption,
                            "hashtag": hashtags,
                            "file_url": None,
                            "view": stats.get(
                                "playCount",
                                0
                            ),
                            "likes": stats.get(
                                "diggCount",
                                0
                            ),
                            "bookmark": 0,
                            "share": stats.get(
                                "shareCount",
                                0
                            ),
                            "post_created_at": post_created_at,

                            # ========================
                            # SENTIMENT
                            # ========================
                            "sentiment_result": None
                        })

                    # ========================
                    # VIDEO TANPA KOMENTAR
                    # ========================
                    if not has_comment:

                        print(
                            f"VIDEO TANPA KOMENTAR: {post_id}"
                        )

                        rows.append({

                            # ========================
                            # COMMENT
                            # ========================
                            "comment_id": None,
                            "name": None,
                            "comment": None,
                            "like": 0,
                            "reply": 0,
                            "comment_created_at": None,

                            # ========================
                            # VIDEO
                            # ========================
                            "post_id": post_id,
                            "username": USERNAME,
                            "followers": followers,
                            "caption": caption,
                            "hashtag": hashtags,
                            "file_url": None,
                            "view": stats.get(
                                "playCount",
                                0
                            ),
                            "likes": stats.get(
                                "diggCount",
                                0
                            ),
                            "bookmark": 0,
                            "share": stats.get(
                                "shareCount",
                                0
                            ),
                            "post_created_at": post_created_at,

                            # ========================
                            # SENTIMENT
                            # ========================
                            "sentiment_result": None
                        })

                # ========================
                # ERROR COMMENT
                # ========================
                except Exception as e:

                    print(
                        f"ERROR COMMENT VIDEO {post_id}: {e}"
                    )

                    rows.append({

                        # ========================
                        # COMMENT
                        # ========================
                        "comment_id": None,
                        "name": None,
                        "comment": None,
                        "like": 0,
                        "reply": 0,
                        "comment_created_at": None,

                        # ========================
                        # VIDEO
                        # ========================
                        "post_id": post_id,
                        "username": USERNAME,
                        "followers": followers,
                        "caption": caption,
                        "hashtag": hashtags,
                        "file_url": None,
                        "view": stats.get(
                            "playCount",
                            0
                        ),
                        "likes": stats.get(
                            "diggCount",
                            0
                        ),
                        "bookmark": 0,
                        "share": stats.get(
                            "shareCount",
                            0
                        ),
                        "post_created_at": post_created_at,

                        # ========================
                        # SENTIMENT
                        # ========================
                        "sentiment_result": None
                    })

            # ========================
            # ERROR VIDEO
            # ========================
            except Exception as e:

                print(f"ERROR VIDEO {post_id}: {e}")

                continue

        # ========================
        # DATAFRAME
        # ========================
        df = pd.DataFrame(rows)

        # DATAFRAME KHUSUS TRENDING
        posts_df = pd.DataFrame(posts_rows)

        # ========================
        # TOTAL VIDEO UNIK
        # ========================
        total_video = df["post_id"].nunique()

        # ========================
        # TOTAL COMMENT
        # ========================
        total_comment = (
            df["comment_id"]
            .notna()
            .sum()
        )

        # ========================
        # INSERT MONGODB
        # ========================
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

            print(
                f"\nINSERT MONGODB : {len(mongo_docs)} DATA"
            )

        # ========================
        # EXPORT CSV LAMA
        # ========================
        df.to_csv(
            OUTPUT_FILE,
            index=False,
            encoding="utf-8-sig",
            sep=";",
            quoting=csv.QUOTE_ALL,
            lineterminator="\n"
        )

        # ========================
        # EXPORT POST CSV
        # ========================
        posts_df.to_csv(
            POST_OUTPUT_FILE,
            index=False,
            encoding="utf-8-sig",
            sep=";",
            quoting=csv.QUOTE_ALL,
            lineterminator="\n"
        )

        # ========================
        # SUMMARY
        # ========================
        print("\n========== SUMMARY ==========")

        print(f"TOTAL VIDEO     : {total_video}")

        print(f"TOTAL KOMENTAR  : {total_comment}")

        print(f"CSV FILE        : {OUTPUT_FILE}")

        print(f"POST CSV        : {POST_OUTPUT_FILE}")

        print("SCRAPING SELESAI")


# ========================
# RUN
# ========================
if __name__ == "__main__":

    asyncio.run(main())