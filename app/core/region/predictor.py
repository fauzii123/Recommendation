import re
from transformers import pipeline

# ========================
# LOAD MODEL
# ========================
classifier = pipeline(
    "text-classification",
    model="papluca/xlm-roberta-base-language-detection"
)

# ========================
# MAPPING
# ========================
LANG_MAP = {
    "en": "United States",
    "id": "Indonesia",
    "es": "Spain",
    "fr": "France",
    "de": "Germany",
    "ar": "Saudi Arabia",
    "ja": "Japan",
    "ko": "South Korea",
    "zh": "China",
    "hi": "India",
    "bn": "Bangladesh",
    "tr": "Turkey",
    "ro": "Romania",
    "pl": "Poland",
}

# ========================
# HINT INDONESIA (DIPERLUAS)
# ========================
INDO_HINT = [
    "yang","dan","itu","di","ke","dari",
    "aku","kamu","gua","gue","loe","lu",
    "apa","ini","itu","bang","kak",
    "banget","aja","doang","dong","sih",
    "gak","ga","nggak","enggak",
    "wkwk","anjir","mantap","kok",
    "kenapa","gimana","gmn","udah","udh"
]

# ========================
# NORMALISASI SLANG
# ========================
SLANG_MAP = {
    "gmn": "gimana",
    "udh": "udah",
    "ga": "tidak",
    "gak": "tidak",
    "nggak": "tidak",
    "dr": "dari"
}

def normalize_text(text: str):
    text = text.lower()
    for k, v in SLANG_MAP.items():
        text = re.sub(rf'\b{k}\b', v, text)
    return text

# ========================
# CLEAN TEXT
# ========================
def clean_text(text: str):
    text = text.strip()
    text = re.sub(r"http\S+|www\S+", "", text)
    return text

# ========================
# DETEKSI SCRIPT
# ========================
def detect_by_script(text):
    # Jepang: Hiragana/Katakana (lebih spesifik dulu)
    if re.search(r'[\u3040-\u30ff]', text):
        return "ja"

    # Korea
    if re.search(r'[\uac00-\ud7af]', text):
        return "ko"

    # China (hanya Hanzi tanpa Jepang)
    if re.search(r'[\u4e00-\u9fff]', text):
        return "zh"

    # Arab
    if re.search(r'[\u0600-\u06FF]', text):
        return "ar"

    # Bengali
    if re.search(r'[\u0980-\u09FF]', text):
        return "bn"
    
    # Hindi
    if re.search(r'[\u0900-\u097F]', text):
        return "hi"

    return None

# ========================
# DETEKSI INDONESIA
# ========================
def is_indonesian(text: str):
    return any(word in text for word in INDO_HINT)

# ========================
# DETEKSI ENGLISH SIMPLE
# ========================
def is_english(text: str):
    english_words = ["the", "is", "are", "do", "does", "why", "what", "how", "this", "that", "i", "you"]
    return any(word in text.split() for word in english_words)

# ========================
# MAIN FUNCTION
# ========================
def predict_region(text: str):
    if not text or not text.strip():
        return {"error": "Text kosong"}

    cleaned = clean_text(text)
    normalized = normalize_text(cleaned)

    # ========================
    # 1. SCRIPT DETECTION
    # ========================
    script_lang = detect_by_script(normalized)
    if script_lang:
        return {
            "text": text,
            "language_code": script_lang,
            "language": LANG_MAP.get(script_lang, "Unknown")
        }

    # ========================
    # 2. RULE INDONESIA
    # ========================
    if is_indonesian(normalized):
        return {
            "text": text,
            "language_code": "id",
            "language": "Indonesia"
        }

    # ========================
    # 3. RULE ENGLISH (FIX ERROR BESAR)
    # ========================
    if is_english(normalized):
        return {
            "text": text,
            "language_code": "en",
            "language": "United States"
        }

    # ========================
    # 4. MODEL
    # ========================
    try:
        result = classifier(normalized)[0]
        lang_code = result["label"]
        confidence = result["score"]

        print(f"DEBUG → {normalized} | {lang_code} | {confidence:.2f}")

        if confidence < 0.6:
            lang_code = "unknown"

    except:
        lang_code = "unknown"

    # ========================
    # FIX BIAS
    # ========================
    if lang_code == "bg":
        lang_code = "ro"

    return {
        "text": text,
        "language_code": lang_code,
        "language": LANG_MAP.get(lang_code, "Unknown")
    }