import sys
import os

# supaya bisa import dari app/
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(BASE_DIR)

from app.core.age.predictor import predict_age

print("=== TEST AGE PREDICTION ===")
print("Ketik 'exit' untuk keluar\n")

while True:
    comment = input("Masukkan comment: ")

    if comment.lower() == "exit":
        print("Program selesai.")
        break

    result = predict_age(comment)

    print("\n===== HASIL =====")

    if "error" in result:
        print("Error:", result["error"])
    else:
        print("Comment        :", result.get("comment"))
        print("Label Umur     :", result.get("age_label"))        # 🔥 baru
        print("Estimasi Umur  :", result.get("age_estimation"))   # 🔥 baru
        print("Confidence     :", result.get("confidence"))

    print("=" * 50 + "\n")