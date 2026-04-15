import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../")))

import re
from datetime import datetime
from app.services.mongodb import get_database
from app.services.database import engine
from sqlalchemy import text

# ========================
# CLEAN TEXT
# ========================
def clean_text(text):
    if not text:
        return ""

    text = re.sub(r"<.*?>", "", text)
    text = re.sub(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]", "", text)
    text = re.sub(r"\s+", " ", text)

    return text.strip()


def split_caption_hashtag(caption, hashtag=""):
    if not hashtag:
        hashtags = re.findall(r"#\w+", caption)
        hashtag = ",".join(hashtags)

    caption = re.sub(r"#\w+", "", caption)

    return clean_text(caption), clean_text(hashtag)


def run():
    db = get_database()
    collection = db["raw_instagram_posts"]

    docs = list(collection.find({"status": "RAW"}))

    if not docs:
        print("⚠️ Tidak ada data RAW Instagram")
        return

    with engine.begin() as conn:

        for doc in docs:
            r = doc.get("raw_data", {})

            caption, hashtag = split_caption_hashtag(
                r.get("caption", ""),
                r.get("hashtag", "")
            )

            if not caption:
                continue

            # cek existing
            result = conn.execute(text("""
                SELECT id FROM app.instagram_posts
                WHERE caption = :caption AND file_url = :file_url
            """), {
                "caption": caption,
                "file_url": r.get("file_url")
            }).fetchone()

            if result:
                post_id = result[0]
            else:
                insert = conn.execute(text("""
                    INSERT INTO app.instagram_posts
                    (user_id, caption, hashtag, file_url, likes, views, created_at, updated_at)
                    VALUES (1, :caption, :hashtag, :file_url, :likes, :views, :now, :now)
                    RETURNING id
                """), {
                    "caption": caption,
                    "hashtag": hashtag,
                    "file_url": r.get("file_url"),
                    "likes": int(r.get("like", 0)),
                    "views": int(r.get("views", 0)),
                    "now": datetime.now()
                })

                post_id = insert.fetchone()[0]

            # insert comment
            if r.get("comment"):
                conn.execute(text("""
                    INSERT INTO app.instagram_comments
                    (post_id, name, comment, reply, created_at, updated_at)
                    VALUES (:post_id, :name, :comment, :reply, :now, :now)
                """), {
                    "post_id": post_id,
                    "name": clean_text(r.get("name", "")),
                    "comment": clean_text(r.get("comment")),
                    "reply": int(r.get("reply", 0)),
                    "now": datetime.now()
                })

            # update mongo
            collection.update_one(
                {"_id": doc["_id"]},
                {
                    "$set": {
                        "status": "PROCESSED",
                        "processed_at": datetime.now()
                    }
                }
            )

    print("✅ Instagram data berhasil diproses")

if __name__ == "__main__":
    run()