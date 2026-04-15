# LIB
pip install pymongo
pip install python-dotenv
pip install psycopg2-binary
pip install Sastrawi
pip install langdetect
pip install tiktoken 
pip install protobuf
pip install transformers torch langdetect sentencepiece protobuf
pip install sqlalchemy
pip install pandas
pip install dotenv
pip install psycopg2
pip install tiktokapi
pip install transformers torch

# SCRAPING IG
# Ambil data
python app/jobs/instagram/fetch.py
# Masuk MongoDB
python app/jobs/instagram/ingest.py
# Data clean masuk server/postgres
python app/jobs/instagram/process.py

# SCRAPING TIKTOK
# Ambil data
python app/jobs/tiktok/fetch.py
# Masuk MongoDB
python app/jobs/tiktok/ingest.py
# Data clean masuk server/postgres
python app/jobs/tiktok/process.py

#  TEST SENTIMENT
python scripts/test_sentiment.py

# TEST GENDER
python -m scripts.test_gender

# TEST AGE
python -m scripts.test_age

# TEST REGION
python scripts/test_region.py

# LABEL REGION
python scripts/label_region.py

# NOTE: Ada penambahakan field pada tiktok_comments dan instagram_comments dengan nama field (language_code dan language)
