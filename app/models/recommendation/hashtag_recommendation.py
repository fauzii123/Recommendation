from app.services.postgresql import get_dataframe

def get_top_hashtags(
    platform="tiktok",
    limit=5
):

    query = f"""

    SELECT
        hashtag
    FROM app.hashtag_popular
    WHERE platform = '{platform}'
    ORDER BY created_at DESC
    LIMIT {limit}

    """

    df = get_dataframe(query)

    return df["hashtag"].tolist()