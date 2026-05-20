import pandas as pd

WEIGHT_ER = 0.35
WEIGHT_VELOCITY = 0.50
WEIGHT_FRESHNESS = 0.15

def normalize(series):

    min_val = series.min()
    max_val = series.max()

    if min_val == max_val:

        return pd.Series(
            [0] * len(series),
            index=series.index
        )

    return (
        (series - min_val) /
        (max_val - min_val)
    )

def calculate_trending_score(df):

    df["engagement_norm"] = normalize(
        df["engagement_rate"]
    )

    df["velocity_norm"] = normalize(
        df["velocity"]
    )

    df["freshness_norm"] = normalize(
        df["freshness"]
    )

    df["trending_score"] = (

        df["engagement_norm"] * WEIGHT_ER +

        df["velocity_norm"] * WEIGHT_VELOCITY +

        df["freshness_norm"] * WEIGHT_FRESHNESS
    )

    return df