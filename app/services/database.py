from sqlalchemy import create_engine, text
import pandas as pd
from app.services.config import get_database_url

# ========================
# ENGINE
# ========================
engine = create_engine(get_database_url(), pool_pre_ping=True)

# ========================
# GET ENGINE
# ========================
def get_engine():
    return engine

# ========================
# GENERIC UPDATE
# ========================
def update_column(table, column, value, row_id):
    query = text(f"""
        UPDATE {table}
        SET {column} = :value
        WHERE id = :id
    """)

    with engine.begin() as conn:
        conn.execute(query, {"value": value, "id": row_id})

# ========================
# REGION
# ========================
def insert_region_result(data: dict):
    query = text("""
        INSERT INTO app.region_results 
        (text, country_code, language)
        VALUES (:text, :code, :lang)
    """)

    with engine.begin() as conn:
        conn.execute(query, {
            "text": data["text"],
            "code": data["country_code"],
            "lang": data["language"]
        })

def get_comments(table_name):
    query = text(f"""
        SELECT id, comment
        FROM {table_name}
        WHERE (language IS NULL OR language_code IS NULL)
          AND comment IS NOT NULL
          AND comment != ''
    """)

    with engine.connect() as conn:
        df = pd.read_sql(query, conn)

    return df


def update_region(table_name, row_id, language_code, language):
    query = text(f"""
        UPDATE {table_name}
        SET language_code = :code,
            language = :lang
        WHERE id = :id
    """)

    with engine.begin() as conn:
        conn.execute(query, {
            "code": language_code,
            "lang": language,
            "id": row_id
        })