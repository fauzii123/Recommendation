# import requests
# import pandas as pd
# import re
# import time

# ACCESS_TOKEN = "EAAMXSWHjD9YBRSPTvOADWRSQP55RyaPvHdvvP91E65Dpp1u0eyjVFLk5KxTUKGQFHN5Jm0ZBHIhYlkWIT6d6kCZCph21geZCCSwdLqAqDzHnNXGGdtaPdmGWwBkY3bys9sEZCyZAXCIJ53DPlA7TxllUFJPcwGLEBUFuMZBSUqRn5J110YQF0yTHFlfbmQ4n4nuFcKHvRFrozqDIHJ3l0OkmrnkZCsASGPO1ME6gnjnCx4wgovQWCZBtf40GZB4QoPD8ZC6CnZAdzFKfrIZA"
# IG_USER_ID = "17841479729976308"
# API_VERSION = "v24.0"
# BASE_URL = f"https://graph.facebook.com/{API_VERSION}"

# CSV_FILE = "storage/instagram/instagram_meta.csv"

# def get_followers():
#     url = f"{BASE_URL}/{IG_USER_ID}"
#     params = {
#         "fields": "followers_count,media_count,username",
#         "access_token": ACCESS_TOKEN
#     }

#     res = requests.get(url, params=params).json()
    
#     followers = res.get("followers_count", 0)
#     username = res.get("username", "")
#     media_count = res.get("media_count", 0)

#     print("Username:", username)
#     print("Followers:", followers)
#     print("Total Media:", media_count)

#     return followers

# followers_count = get_followers()

# def clean_caption_and_hashtag(caption: str):
#     if not caption:
#         return "", ""

#     hashtags = re.findall(r"#\w+", caption)
#     caption_clean = re.sub(r"#\w+", "", caption)
#     caption_clean = re.sub(r"\s+", " ", caption_clean).strip()

#     return caption_clean, " ".join(hashtags)

# media_url = f"{BASE_URL}/{IG_USER_ID}/media"
# media_params = {
#     "fields": "id,caption,media_type,timestamp,like_count,comments_count,permalink",
#     "limit": 50,
#     "access_token": ACCESS_TOKEN
# }

# media_data = requests.get(media_url, params=media_params).json().get("data", [])
# print("Total media:", len(media_data))

# rows = []

# for post in media_data:
#     raw_caption = post.get("caption", "")
#     caption_clean, hashtag = clean_caption_and_hashtag(raw_caption)

#     post_base = {
#         "post_id": post.get("id"),
#         "media_type": post.get("media_type"),
#         "file_url": post.get("permalink"),
#         "caption": caption_clean,
#         "hashtag": hashtag,
#         "like": post.get("like_count", 0),
#         "comment_engagement": post.get("comments_count", 0),
#         "views": post.get("video_view_count", 0),
#         "followers": followers_count,
#         "timestamp": post.get("timestamp"),
#     }

#     comment_url = f"{BASE_URL}/{post['id']}/comments"
#     comment_params = {
#         "fields": "id,username,text",
#         "limit": 50,
#         "access_token": ACCESS_TOKEN
#     }

#     comments = requests.get(comment_url, params=comment_params).json().get("data", [])

#     for c in comments:
#         rows.append({
#             **post_base,
#             "comment_id": c.get("id"),
#             "name": c.get("username"),
#             "comment": c.get("text"),
#             "reply": 0,
#         })

#         time.sleep(0.8)

#     time.sleep(1.2)

# df = pd.DataFrame(rows)

# df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce").dt.tz_localize(None)

# df.to_csv(CSV_FILE, index=False, encoding="utf-8-sig")

# print("TOTAL ROW:", len(df))
# print("CSV:", CSV_FILE)
# print("SELESAI")

import requests
import pandas as pd
import re
import time
import os
import sys
from datetime import datetime

# ========================
# FIX IMPORT PATH
# ========================
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))
from app.services.mongodb import get_database

# ========================
# CONFIG
# ========================
ACCESS_TOKEN = "EAAMXSWHjD9YBRSPTvOADWRSQP55RyaPvHdvvP91E65Dpp1u0eyjVFLk5KxTUKGQFHN5Jm0ZBHIhYlkWIT6d6kCZCph21geZCCSwdLqAqDzHnNXGGdtaPdmGWwBkY3bys9sEZCyZAXCIJ53DPlA7TxllUFJPcwGLEBUFuMZBSUqRn5J110YQF0yTHFlfbmQ4n4nuFcKHvRFrozqDIHJ3l0OkmrnkZCsASGPO1ME6gnjnCx4wgovQWCZBtf40GZB4QoPD8ZC6CnZAdzFKfrIZA"
IG_USER_ID = "17841479729976308"
API_VERSION = "v24.0"
BASE_URL = f"https://graph.facebook.com/{API_VERSION}"

CSV_FILE = "storage/instagram/instagram_meta.csv"
os.makedirs("storage/instagram", exist_ok=True)

# ========================
# GET MONGO
# ========================
db = get_database()
collection = db["raw_instagram_posts"]

# ========================
# FUNCTIONS
# ========================
def get_followers():
    url = f"{BASE_URL}/{IG_USER_ID}"
    params = {
        "fields": "followers_count,media_count,username",
        "access_token": ACCESS_TOKEN
    }

    res = requests.get(url, params=params).json()
    
    return res.get("followers_count", 0)


def clean_caption_and_hashtag(caption: str):
    if not caption:
        return "", ""

    hashtags = re.findall(r"#\w+", caption)
    caption_clean = re.sub(r"#\w+", "", caption)
    caption_clean = re.sub(r"\s+", " ", caption_clean).strip()

    return caption_clean, " ".join(hashtags)


# ========================
# MAIN PROCESS
# ========================
followers_count = get_followers()

media_url = f"{BASE_URL}/{IG_USER_ID}/media"
media_params = {
    "fields": "id,caption,media_type,timestamp,like_count,comments_count,permalink",
    "limit": 50,
    "access_token": ACCESS_TOKEN
}

media_data = requests.get(media_url, params=media_params).json().get("data", [])

rows = []

for post in media_data:

    raw_caption = post.get("caption", "")
    caption_clean, hashtag = clean_caption_and_hashtag(raw_caption)

    post_base = {
        "post_id": post.get("id"),
        "media_type": post.get("media_type"),
        "file_url": post.get("permalink"),
        "caption": caption_clean,
        "hashtag": hashtag,
        "like": post.get("like_count", 0),
        "comment_engagement": post.get("comments_count", 0),
        "views": post.get("video_view_count", 0),
        "followers": followers_count,
        "timestamp": post.get("timestamp"),
    }

    comment_url = f"{BASE_URL}/{post['id']}/comments"
    comment_params = {
        "fields": "id,username,text",
        "limit": 50,
        "access_token": ACCESS_TOKEN
    }

    comments = requests.get(comment_url, params=comment_params).json().get("data", [])

    for c in comments:
        rows.append({
            **post_base,
            "comment_id": c.get("id"),
            "name": c.get("username"),
            "comment": c.get("text"),
            "reply": 0,
        })

        time.sleep(0.5)

    time.sleep(1)

# ========================
# 🔥 INSERT KE MONGODB (BULK)
# ========================
if rows:
    mongo_docs = [
        {
            "platform": "instagram",
            "raw_data": row,
            "scraped_at": datetime.now(),
            "status": "RAW"
        }
        for row in rows
    ]

    collection.insert_many(mongo_docs)

# ========================
# CSV BACKUP
# ========================
df = pd.DataFrame(rows)

df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce").dt.tz_localize(None)

df.to_csv(CSV_FILE, index=False, encoding="utf-8-sig")

print("✅ TOTAL ROW:", len(df))
print("✅ CSV:", CSV_FILE)
print("✅ SELESAI")