import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from app.core.region.predictor import predict_region

print("=== TEST REGION ===")
print("Ketik 'exit' untuk keluar\n")

while True:
    text = input("Masukkan komentar: ")

    if text.lower() == "exit":
        break

    result = predict_region(text)

    if "error" in result:
        print(result["error"])
        continue

    print("\n=== HASIL ===")
    print("Text        :", result["text"])
    print("Language Code:", result["language_code"])
    print("Language    :", result["language"])
    print("=================\n")