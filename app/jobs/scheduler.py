import subprocess
import time
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

while True:
    print("Start pipeline...")
    # Tiktok
    subprocess.run(["python", os.path.join(BASE_DIR, "app/jobs/tiktok/fetch.py")])
    subprocess.run(["python", os.path.join(BASE_DIR, "app/jobs/tiktok/process.py")])

    # Instagram
    subprocess.run(["python", os.path.join(BASE_DIR, "app/jobs/instagram/fetch.py")])
    subprocess.run(["python", os.path.join(BASE_DIR, "app/jobs/instagram/process.py")])

    # Labeling
    subprocess.run(["python", os.path.join(BASE_DIR, "app/jobs/labeling/label_all.py")])
    print("Selesai. Tunggu 7 Hari...\n")

    time.sleep(604800)