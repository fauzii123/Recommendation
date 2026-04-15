import os
import pandas as pd
import joblib
from collections import Counter
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score

from imblearn.over_sampling import RandomOverSampler

from ...database import get_engine
from ...preprocessing import clean_text

def load_data_from_db():
    engine = get_engine()

    query = """
        SELECT name, comment, age_estimation
        FROM tiktok_comments
        WHERE age_estimation IS NOT NULL

        UNION ALL

        SELECT name, comment, age_estimation
        FROM instagram_comments
        WHERE age_estimation IS NOT NULL
    """

    df = pd.read_sql(query, engine)
    return df


if __name__ == "__main__":

    print("Loading age training data...")
    df = load_data_from_db()

    if df.empty:
        print("Tidak ada data age_estimation untuk training.")
        exit()

    df = df.dropna()
    df = df.drop_duplicates(subset=["comment"])

    df["combined"] = df.apply(
        lambda row: clean_text(str(row["name"])) + " " + clean_text(str(row["comment"])),
        axis=1
    )

    X = df["combined"]
    y = df["age_estimation"]

    print("\nDistribusi sebelum balancing:")
    print(Counter(y))

    tfidf = TfidfVectorizer(
        max_features=6000,
        ngram_range=(1,2),
        min_df=2
    )

    X_vec = tfidf.fit_transform(X)

    # 🔥 Split dulu sebelum oversampling (benar secara ML)
    X_train, X_test, y_train, y_test = train_test_split(
        X_vec,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    ros = RandomOverSampler(random_state=42)
    X_train, y_train = ros.fit_resample(X_train, y_train)

    print("\nDistribusi setelah balancing:")
    print(Counter(y_train))

    model = LogisticRegression(
        max_iter=2000,
        multi_class="multinomial"
    )

    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)

    print("\n===== AGE MODEL EVALUATION =====")
    print("Accuracy:", round(accuracy_score(y_test, y_pred), 4))
    print(classification_report(y_test, y_pred))

    BASE_DIR = Path(__file__).resolve().parents[3]
    MODEL_DIR = BASE_DIR / "saved_models"

    os.makedirs(MODEL_DIR, exist_ok=True)

    joblib.dump(model, MODEL_DIR / "age_lr_model.pkl")
    joblib.dump(tfidf, MODEL_DIR / "age_tfidf.pkl")

    print("\nAge model berhasil disimpan!")
