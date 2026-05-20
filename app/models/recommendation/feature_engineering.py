from datetime import datetime

NOW = datetime.now()

def generate_features(df):

    # engagement rate
    df["engagement_rate"] = (

        df["likes"] +
        df["comments"] +
        df["share"]

    ) / df["view"].replace(0, 1)

    # age hours
    df["age_hours"] = (
        NOW - df["post_created_at"]
    ).dt.total_seconds() / 3600

    df["age_hours"] = df[
        "age_hours"
    ].clip(lower=1)

    # velocity
    df["velocity"] = (
        df["view"] /
        df["age_hours"]
    )

    # freshness
    df["freshness"] = (
        1 / (1 + df["age_hours"])
    )

    return df