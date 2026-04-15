import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from app.core.gender.predictor import predict_gender

print("=== TEST GENDER PREDICTION ===")
print("Ketik 'exit' untuk keluar\n")

while True:
    nama = input("Masukkan nama: ")

    if nama.lower() == "exit":
        print("Program selesai.")
        break

    result = predict_gender(nama)

    print("\n===== HASIL =====")

    if "error" in result:
        print(result["error"])
    else:
        print("Nama       :", result["name"])
        print("Clean Name :", result["clean_name"])
        print("Gender     :", result["gender"])
        print("Confidence :", result["confidence"])

    print("=" * 40 + "\n")