import sys
import os
import pandas as pd
from sqlalchemy import text

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../.."))
sys.path.append(BASE_DIR)

from app.services.database import engine
from app.core.sentiment.predictor import predict_sentiment
from app.core.region.predictor import predict_region
from app.core.age.predictor import predict_age
from app.core.gender.predictor import predict_gender

BATCH_SIZE = 100

TABLES = [
    "app.tiktok_comments",
    "app.instagram_comments"
]

print("🚀 Start labeling pipeline...\n")

for table in TABLES:

    print(f"📂 Processing: {table}")
    total_updated = 0

    while True:

        query = f"""
        SELECT id, comment
        FROM {table}
        WHERE 
            sentiment IS NULL OR
            language IS NULL OR
            language_code IS NULL OR
            age_estimation IS NULL OR
            gender_estimation IS NULL OR
            confidence IS NULL
        LIMIT :limit
        """

        df = pd.read_sql(text(query), engine, params={"limit": BATCH_SIZE})

        if df.empty:
            print(f"✅ Semua data di {table} sudah dilabel\n")
            break

        print(f"📊 Batch diproses: {len(df)}")

        updates = []

        for _, row in df.iterrows():

            comment = row["comment"]

            if not comment or not str(comment).strip():
                continue

            # 🔥 OPTIONAL PROTECTION (TEXT PANJANG)
            if len(comment) > 1000:
                comment = comment[:1000]

            try:
                s = predict_sentiment(comment)
                r = predict_region(comment)
                a = predict_age(comment)
                g = predict_gender(comment)

                if "error" not in s:
                    sentiment = s.get("label")
                    confidence = s.get("confidence")
                else:
                    sentiment = "ERROR"
                    confidence = 0
                    print(f"⚠️ Sentiment error ID {row['id']}: {s}")

                if "error" not in r:
                    language = r.get("language")
                    language_code = r.get("language_code")
                else:
                    language = "UNKNOWN"
                    language_code = "xx"
                    print(f"⚠️ Region error ID {row['id']}: {r}")

                if "error" not in a:
                    age = a.get("age_estimation")
                else:
                    age = "UNKNOWN"
                    print(f"⚠️ Age error ID {row['id']}: {a}")

                if "error" not in g:
                    gender = g.get("gender")
                else:
                    gender = "UNKNOWN"
                    print(f"⚠️ Gender error ID {row['id']}: {g}")

                updates.append({
                    "id": row["id"],
                    "sentiment": sentiment,
                    "confidence": confidence,
                    "language": language,
                    "language_code": language_code,
                    "age": age,
                    "gender": gender
                })

            except Exception as e:
                print(f"❌ Error ID {row['id']}: {e}")
                continue

        if len(updates) == 0:
            print("⚠️ Tidak ada data berhasil diproses, stop\n")
            break

        with engine.begin() as conn:
            for u in updates:
                conn.execute(text(f"""
                    UPDATE {table}
                    SET 
                        sentiment = COALESCE(:sentiment, sentiment),
                        confidence = COALESCE(:confidence, confidence),
                        language = COALESCE(:language, language),
                        language_code = COALESCE(:language_code, language_code),
                        age_estimation = COALESCE(:age, age_estimation),
                        gender_estimation = COALESCE(:gender, gender_estimation)
                    WHERE id = :id
                """), u)

        total_updated += len(updates)

        print(f"✅ Batch selesai: {len(updates)}\n")

    print(f"🎯 Total update {table}: {total_updated}\n")

print("🎯 Labeling selesai!\n")