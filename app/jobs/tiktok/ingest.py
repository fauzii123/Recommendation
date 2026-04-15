import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../")))

import csv
from datetime import datetime
from app.services.mongodb import get_database

def run():
    csv_path = "storage/tiktok/tiktok_data.csv"

    db = get_database()
    collection = db["raw_tiktok_posts"]

    with open(csv_path, newline='', encoding="utf-8") as file:
        reader = csv.DictReader(file, delimiter=';')

        for row in reader:
            collection.insert_one({
                "platform": "tiktok",
                "raw_data": row,
                "ingested_at": datetime.now(),
                "status": "RAW"
            })

    print("✅ TikTok RAW data masuk MongoDB")

if __name__ == "__main__":
    run()