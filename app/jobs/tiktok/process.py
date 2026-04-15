import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../")))

import re
from datetime import datetime
from sqlalchemy import text
from app.services.mongodb import get_database
from app.services.database import engine

# ========================
# CLEAN TEXT (SAMA Laravel)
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


def run():
    db = get_database()
    collection = db["raw_tiktok_posts"]

    docs = list(collection.find({"status": "RAW"}))

    if not docs:
        print("⚠️ Tidak ada data RAW TikTok")
        return

    with engine.begin() as conn:

        for doc in docs:
            r = doc.get("raw_data", {})

            insert = conn.execute(text("""
                INSERT INTO app.tiktok_posts
                (user_id, post_id, username, caption, hashtag, file_url,
                 view, likes, bookmark, share, post_created_at, created_at, updated_at)
                VALUES
                (1, :post_id, :username, :caption, :hashtag, :file_url,
                 :view, :likes, :bookmark, :share, :post_created_at, :now, :now)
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

            # insert comment
            if r.get("comment"):
                conn.execute(text("""
                    INSERT INTO app.tiktok_comments
                    (post_id, name, comment, likes, reply, sentiment_result,
                     comment_created_at, created_at, updated_at)
                    VALUES
                    (:post_id, :name, :comment, :likes, :reply, NULL,
                     :comment_created_at, :now, :now)
                """), {
                    "post_id": post_id,
                    "name": clean_text(r.get("name", "")),
                    "comment": clean_text(r.get("comment")),
                    "likes": int(r.get("like", 0)),
                    "reply": int(r.get("reply", 0)),
                    "comment_created_at": r.get("comment_created_at"),
                    "now": datetime.now()
                })

            # update Mongo status
            collection.update_one(
                {"_id": doc["_id"]},
                {
                    "$set": {
                        "status": "PROCESSED",
                        "processed_at": datetime.now()
                    }
                }
            )

    print("✅ TikTok RAW data berhasil diproses")

if __name__ == "__main__":
    run()