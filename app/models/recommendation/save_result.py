import os

def save_to_csv(df):

    os.makedirs(
        "storage/result",
        exist_ok=True
    )

    df.to_csv(
        "storage/result/recommendation_result.csv",
        index=False
    )