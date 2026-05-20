import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../")))

import re
from datetime import datetime
from sqlalchemy import text
from app.services.mongodb import get_database
from app.services.database import engine

# ========================
# CLEAN TEXT
# ========================
def clean_text(text):
    if not text:
        return ""

    text = re.sub(
        r"[\U0001F300-\U0001F6FF"
        r"\U0001F700-\U0001F77F"
        r"\U0001F780-\U0001F7FF"
        r"\U0001F800-\U0001F8FF"
        r"\U0001F900-\U0001F9FF"
        r"\U0001FA00-\U0001FAFF"
        r"\u2600-\u26FF"
        r"\u2700-\u27BF]",
        "",
        text
    )

    text = re.sub(r"\s+", " ", text)
    return text.strip()

# ========================
# PROCESS HASHTAG
# ========================
def process_hashtag(conn):
    db = get_database()
    collection = db["tiktok_top_hashtags"]

    doc = collection.find_one(sort=[("created_at", -1)])

    if not doc:
        print("Tidak ada data hashtag")
        return

    hashtags = doc.get("data", [])

    for item in hashtags:
        conn.execute(text("""
            INSERT INTO app.hashtag_popular (hashtag, platform, created_at, updated_at)
            VALUES (:hashtag, :platform, :now, :now)
            ON CONFLICT (hashtag, platform)
            DO UPDATE SET updated_at = CURRENT_TIMESTAMP
        """), {
            "hashtag": item["hashtag"],
            "platform": "tiktok",
            "now": datetime.now()
        })

    print("Hashtag masuk PostgreSQL")

# ========================
# MAIN PROCESS
# ========================
def run():
    db = get_database()
    collection = db["raw_tiktok_posts"]

    docs = list(collection.find({"status": "RAW"}))

    with engine.begin() as conn:

        # ========================
        # 1. PROCESS TIKTOK POSTS
        # ========================
        if docs:
            print(f"Processing {len(docs)} TikTok posts")

            for doc in docs:
                r = doc.get("raw_data", {})

                # ❗ Skip kalau tidak ada post_id
                if not r.get("post_id"):
                    print("Skip: post_id kosong")
                    continue

                # ========================
                # UPSERT TIKTOK POSTS (ANTI DUPLICATE)
                # ========================
                insert = conn.execute(text("""
                    INSERT INTO app.tiktok_posts
                    (user_id, post_id, username, caption, hashtag, file_url,
                     view, likes, bookmark, share, post_created_at, created_at, updated_at)
                    VALUES
                    (1, :post_id, :username, :caption, :hashtag, :file_url,
                     :view, :likes, :bookmark, :share, :post_created_at, :now, :now)
                    ON CONFLICT (post_id)
                    DO UPDATE SET
                        username = EXCLUDED.username,
                        caption = EXCLUDED.caption,
                        hashtag = EXCLUDED.hashtag,
                        file_url = EXCLUDED.file_url,
                        view = EXCLUDED.view,
                        likes = EXCLUDED.likes,
                        bookmark = EXCLUDED.bookmark,
                        share = EXCLUDED.share,
                        updated_at = CURRENT_TIMESTAMP
                    RETURNING id
                """), {
                    "post_id": r.get("post_id"),
                    "username": r.get("username"),
                    "caption": clean_text(r.get("caption", "")),
                    "hashtag": clean_text(r.get("hashtag", "")),
                    "file_url": r.get("file_url"),
                    "view": int(r.get("view", 0)),
                    "likes": int(r.get("likes", 0)),
                    "bookmark": int(r.get("bookmark", 0)),
                    "share": int(r.get("share", 0)),
                    "post_created_at": r.get("post_created_at"),
                    "now": datetime.now()
                })

                post_id = insert.fetchone()[0]

                # ========================
                # INSERT COMMENT (ANTI DUPLICATE)
                # ========================
                if r.get("comment") and r.get("comment_id"):
                    conn.execute(text("""
                        INSERT INTO app.tiktok_comments
                        (comment_id, post_id, name, comment, likes, reply,
                         comment_created_at, created_at, updated_at)
                        VALUES
                        (:comment_id, :post_id, :name, :comment, :likes, :reply,
                         :comment_created_at, :now, :now)
                        ON CONFLICT (comment_id) DO NOTHING
                    """), {
                        "comment_id": r.get("comment_id"),
                        "post_id": post_id,
                        "name": clean_text(r.get("name", "")),
                        "comment": clean_text(r.get("comment")),
                        "likes": int(r.get("like", 0)),
                        "reply": int(r.get("reply", 0)),
                        "comment_created_at": r.get("comment_created_at"),
                        "now": datetime.now()
                    })

                # ========================
                # UPDATE STATUS MONGODB
                # ========================
                result = collection.update_one(
                    {"_id": doc["_id"]},
                    {
                        "$set": {
                            "status": "PROCESSED",
                            "processed_at": datetime.now()
                        }
                    }
                )

                if result.modified_count == 0:
                    print(f"Warning: Mongo tidak terupdate untuk _id {doc['_id']}")

            print("TikTok posts selesai")

        else:
            print("Tidak ada data RAW TikTok")

        # ========================
        # 2. PROCESS HASHTAG
        # ========================
        process_hashtag(conn)

    print("SEMUA PROCESS SELESAI")

# ========================
# RUN
# ========================
if __name__ == "__main__":
    run()