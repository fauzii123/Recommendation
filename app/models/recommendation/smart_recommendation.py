import google.genai as genai

# =========================
# INIT GEMINI CLIENT
# =========================
client = genai.Client(api_key="AIzaSyBNcpDL1TCw11rkFT-uT-9fXbLGlNV9Zzg")


# =========================
# AI RECOMMENDATION FUNCTION
# =========================
def generate_ai_recommendation(row):
    """
    Generate natural AI recommendation using Gemini.
    Tidak template, full AI-generated text.
    """

    prompt = f"""
    Kamu adalah seorang analis social media profesional yang menganalisis performa konten TikTok.

    Berikut data konten:

    - Engagement Rate: {row['engagement_rate']}
    - Velocity (kecepatan penyebaran): {row['velocity']}
    - Freshness (kebaruan konten): {row['freshness']}

    Tugas kamu:
    - Berikan 1 kalimat rekomendasi singkat
    - Gunakan bahasa natural seperti manusia (bukan template)
    - Jangan menyebut angka secara berlebihan
    - Fokus pada insight, bukan definisi
    - Gaya seperti analis marketing profesional

    Contoh gaya (JANGAN DITIRU PERSIS):
    "Konten ini menunjukkan potensi pertumbuhan yang baik karena mampu menarik perhatian audiens dengan cepat."

    Sekarang buatkan rekomendasi untuk data di atas.
    """

    response = client.models.generate_content(
        model="models/gemini-2.5-flash",
        contents=prompt
    )

    return response.text.strip()


# =========================
# APPLY TO DATAFRAME
# =========================
def generate_recommendation(df):
    """
    Loop semua data dan generate AI recommendation
    """

    recommendations = []

    for _, row in df.iterrows():
        try:
            text = generate_ai_recommendation(row)
        except Exception as e:
            # fallback jika API error
            text = "Konten memiliki performa yang stabil namun perlu peningkatan distribusi."

        recommendations.append(text)

    df["ai_recommendation"] = recommendations

    return df