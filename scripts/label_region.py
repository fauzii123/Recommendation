import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from app.core.region.predictor import predict_region
from app.services.database import get_comments, update_region

TABLES = [
    "app.tiktok_comments",
    "app.instagram_comments"
]

print("=== AUTO LABEL REGION (XLM-R) ===")

for table in TABLES:
    print(f"\nProcessing table: {table}")

    df = get_comments(table)

    if df.empty:
        print("Tidak ada data.")
        continue

    for _, row in df.iterrows():
        text = row["comment"]
        row_id = row["id"]

        result = predict_region(text)

        if "error" in result:
            continue

        update_region(
            table,
            row_id,
            result["language_code"],
            result["language"]
        )

        print(f"[{row_id}] → {result['language_code']} | {result['language']}")

print("\nSelesai!")