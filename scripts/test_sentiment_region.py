import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from app.core.sentiment_region.predictor import predict_all

print("=== TEST ANALYZER (Sentiment + Region) ===")
print("Ketik 'exit' untuk keluar\n")

while True:
    text = input("Masukkan teks: ")

    if text.lower() == "exit":
        break

    result = predict_all(text)

    print("\n===== HASIL =====")

    if "error" in result:
        print(result["error"])
    else:
        print("Text         :", result["text"])
        print("Label        :", result["label"])
        print("Confidence   :", result["confidence"])
        print("Language Code:", result["language_code"])
        print("Language     :", result["language"])

    print("=" * 40 + "\n")