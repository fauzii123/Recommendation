import subprocess
import sys


def run():
    print("START PIPELINE\n")

    # ========================
    # 1. TIKTOK SCRAPER
    # ========================
    print("Menjalankan TikTok Scraper...")

    result = subprocess.run([
        sys.executable,
        "-m",
        "app.scraping.tiktok_scraper"
    ])

    if result.returncode != 0:
        print("Gagal menjalankan TikTok Scraper\n")
    else:
        print("TikTok selesai (MongoDB + CSV)\n")

    # ========================
    # 2. HASHTAG SCRAPER
    # ========================
    print("Menjalankan Popular Hashtag...")

    result = subprocess.run([
        sys.executable,
        "-m",
        "app.scraping.popular_hashtag"
    ])

    if result.returncode != 0:
        print("Gagal menjalankan Hashtag\n")
    else:
        print("Hashtag selesai (MongoDB)\n")

    print("PIPELINE SELESAI")


if __name__ == "__main__":
    run()