import os
import sys

def run():
    script_path = "app/scraping/tiktok_scraper.py"

    if not os.path.exists(script_path):
        print("❌ Python script tidak ditemukan")
        return

    print("🚀 Menjalankan TikTok...")

    status = os.system(f"{sys.executable} {script_path}")

    if status != 0:
        print("❌ Gagal menjalankan Python")
        return

    print("✅ Tiktok selesai (MongoDB + CSV)")

if __name__ == "__main__":
    run()