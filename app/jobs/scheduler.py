import subprocess
import time
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

while True:
    print("Start pipeline...")
    # Tiktok
    subprocess.run(["python", os.path.join(BASE_DIR, "app/jobs/tiktok/fetch.py")])
    subprocess.run(["python", os.path.join(BASE_DIR, "app/jobs/tiktok/ingest.py")])
    subprocess.run(["python", os.path.join(BASE_DIR, "app/jobs/tiktok/process.py")])

    #Instagram
    subprocess.run(["python", os.path.join(BASE_DIR, "app/jobs/instagram/fetch.py")])
    subprocess.run(["python", os.path.join(BASE_DIR, "app/jobs/instagram/ingest.py")])
    subprocess.run(["python", os.path.join(BASE_DIR, "app/jobs/instagram/process.py")])
    print("Selesai. Tunggu 2 Menit...\n")
    time.sleep(120)