from sqlalchemy import create_engine
import pandas as pd

DB_URL = "postgresql://postgres:Rachmat25@localhost:5432/SosialVista"

engine = create_engine(DB_URL)

def get_dataframe(query):

    return pd.read_sql(
        query,
        engine
    )

def execute_query(query):

    with engine.begin() as conn:
        conn.execute(query)