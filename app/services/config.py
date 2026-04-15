# import os
# from dotenv import load_dotenv

# load_dotenv()

# # ========================
# # POSTGRESQL (SERVER)
# # ========================
# DATABASE_URL = os.getenv("DATABASE_URL")

# DB_HOST = os.getenv("DB_HOST")
# DB_USER = os.getenv("DB_USER")
# DB_PASSWORD = os.getenv("DB_PASSWORD")
# DB_PORT = os.getenv("DB_PORT", "5432")
# DB_NAME = os.getenv("DB_NAME")

# def get_database_url():
#     if DATABASE_URL:
#         return DATABASE_URL

#     return f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"


# # ========================
# # MONGODB
# # ========================
# MONGODB_HOST = os.getenv("MONGODB_HOST", "127.0.0.1")
# MONGODB_PORT = int(os.getenv("MONGODB_PORT", 27017))
# MONGODB_DATABASE = os.getenv("MONGODB_DATABASE")

# MONGODB_USERNAME = os.getenv("MONGODB_USERNAME")
# MONGODB_PASSWORD = os.getenv("MONGODB_PASSWORD")
# MONGODB_AUTHDATABASE = os.getenv("MONGODB_AUTHDATABASE", "admin")


# def get_mongo_uri():
#     if MONGODB_USERNAME and MONGODB_PASSWORD:
#         return f"mongodb://{MONGODB_USERNAME}:{MONGODB_PASSWORD}@{MONGODB_HOST}:{MONGODB_PORT}/{MONGODB_AUTHDATABASE}"
    
#     return f"mongodb://{MONGODB_HOST}:{MONGODB_PORT}"

# def get_database_url():
#     if DATABASE_URL:
#         url = DATABASE_URL

#         # 🔥 FIX postgres → postgresql
#         if url.startswith("postgres://"):
#             url = url.replace("postgres://", "postgresql://", 1)

#         return url

#     return f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

import os
from dotenv import load_dotenv

load_dotenv()

# ========================
# POSTGRESQL (LOCAL ONLY)
# ========================
DB_HOST = os.getenv("DB_HOST", "127.0.0.1")
DB_USER = os.getenv("DB_USERNAME")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_PORT = os.getenv("DB_PORT", "5432")
DB_NAME = os.getenv("DB_DATABASE")

def get_database_url():
    return (
        f"postgresql://{DB_USER}:{DB_PASSWORD}"
        f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    )

# ========================
# MONGODB (LOCAL)
# ========================
MONGODB_HOST = os.getenv("MONGODB_HOST", "127.0.0.1")
MONGODB_PORT = int(os.getenv("MONGODB_PORT", 27017))
MONGODB_DATABASE = os.getenv("MONGODB_DATABASE")

def get_mongo_uri():
    return f"mongodb://{MONGODB_HOST}:{MONGODB_PORT}"