import pandas as pd

def clean_data(df):

    # datetime
    df["post_created_at"] = pd.to_datetime(
        df["post_created_at"],
        errors="coerce"
    )

    # remove invalid datetime
    df = df.dropna(
        subset=["post_created_at"]
    )

    numeric_columns = [
        "view",
        "likes",
        "comments",
        "share"
    ]

    for col in numeric_columns:

        df[col] = pd.to_numeric(
            df[col],
            errors="coerce"
        ).fillna(0)

        df[col] = df[col].clip(lower=0)

    return df