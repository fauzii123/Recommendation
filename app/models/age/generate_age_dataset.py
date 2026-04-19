import csv

# ========================
# BASE VOCAB
# ========================
base_vocab = {
    "Silent": [
        "saya", "kiranya", "hendaknya", "demikian", "oleh karena itu",
        "dengan demikian", "adapun", "bahwasanya", "seyogianya"
    ],
    "Boomers": [
        "saya", "sangat", "sekali", "tentunya", "cukup baik",
        "sangat membantu", "saya rasa", "saya merasa"
    ],
    "Gen X": [
        "cukup", "sangat", "membantu", "efisien", "efektif",
        "fitur", "aplikasi", "mudah digunakan"
    ],
    "Milenial": [
        "menurut saya", "cukup", "lumayan", "kayaknya",
        "sepertinya", "cukup bagus", "menarik"
    ],
    "Gen Z": [
        "anjir", "wkwk", "gila", "parah", "sumpah",
        "fix", "gas", "auto", "vibes"
    ],
    "Gen Alpha": [
        "aku", "suka", "seru", "hehe", "lucu",
        "main", "game", "yay", "wow"
    ]
}

# ========================
# EXPAND FUNCTION
# ========================
def expand_vocab(base_list, target=100):
    suffix = ["banget", "nih", "dong", "ya", "sih", ""]
    prefix = ["", "super", "cukup", "agak", "lumayan"]
    typo = ["", "bgt", "bgtt", "bnget"]

    words = set()

    for base in base_list:
        for pre in prefix:
            for suf in suffix:
                for t in typo:
                    text = f"{pre} {base} {suf} {t}".strip()
                    words.add(text)

    words = list(words)

    if len(words) > target:
        words = words[:target]

    return words

# ========================
# GENERATE + SAVE CSV
# ========================
output_file = "generation_vocab.csv"

with open(output_file, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["comment", "age_estimation"])

    for gen, words in base_vocab.items():
        print(f"Generating {gen}...")

        expanded_words = expand_vocab(words, 100)

        for text in expanded_words:
            writer.writerow([text, gen])

print("\n✅ CSV berhasil dibuat:", output_file)