import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from app.core.age.predictor import predict_age

print("=== TEST AGE PREDICTION ===")
print("Ketik 'exit' untuk keluar\n")

while True:
    name = input("Masukkan nama: ")

    if name.lower() == "exit":
        print("Program selesai.")
        break

    comment = input("Masukkan comment: ")

    result = predict_age(name, comment)

    print("\n===== HASIL =====")

    if "error" in result:
        print(result["error"])
    else:
        print("Nama       :", result["name"])
        print("Comment    :", result["comment"])
        print("Age        :", result["age_prediction"])
        print("Confidence :", result["confidence"])

    print("=" * 40 + "\n")