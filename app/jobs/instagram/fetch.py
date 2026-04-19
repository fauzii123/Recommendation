import os

def run():
    script_path = "app/scraping/instagram_meta.py"

    if not os.path.exists(script_path):
        print("❌ Python script tidak ditemukan")
        return

    status = os.system(f"python {script_path}")

    if status != 0:
        print("❌ Gagal menjalankan Python")
        return

    print("✅ Instagram CSV berhasil dibuat")

if __name__ == "__main__":
    run()