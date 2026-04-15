import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from app.core.sentiment.predictor import predict_sentiment

print("=== Test Sentiment IndoBERT ===")
print("Ketik 'exit' untuk keluar\n")

while True:
    text = input("Masukkan teks: ")

    if text.lower() == "exit":
        print("Program selesai.")
        break

    result = predict_sentiment(text)

    print("\n===== HASIL =====")
    
    if "error" in result:
        print(result["error"])
    else:
        print("Text       :", result["text"])
        print("Label      :", result["label"])
        print("Confidence :", result["confidence"])
    
    print("=" * 40 + "\n")