def get_best_posting_time(df):

    df["hour"] = df[
        "post_created_at"
    ].dt.hour

    grouped = df.groupby(
        "hour"
    )["engagement_rate"].mean()

    best_hour = grouped.idxmax()

    start = str(best_hour).zfill(2)
    end = str((best_hour + 2) % 24).zfill(2)

    return f"{start}:00 - {end}:00"