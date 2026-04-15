import re

# ========================
# CLEAN TEXT
# ========================
def clean_text(text: str) -> str:
    if not text:
        return ""

    text = text.lower()
    text = re.sub(r"http\S+|www\S+", "", text)
    text = re.sub(r"@\w+", "", text)
    text = re.sub(r"#\w+", "", text)
    text = re.sub(r"\d+", "", text)
    text = re.sub(r"[^a-zA-Z\s]", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


# ========================
# NORMALIZATION (optional)
# ========================
def normalize_text(text: str) -> str:
    # bisa kamu isi nanti (slang, stopword, dll)
    return text


# ========================
# FINAL PIPELINE
# ========================
def preprocess_pipeline(text: str) -> str:
    text = clean_text(text)
    text = normalize_text(text)
    return text