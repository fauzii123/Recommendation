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
pip install schedule

# SCRAPING IG
# Ambil data + Masuk MongoDB
python app/jobs/instagram/fetch.py
# Data clean masuk server/postgres
python app/jobs/instagram/process.py

# SCRAPING TIKTOK
# Ambil data + Masuk MongoDB
python app/jobs/tiktok/fetch.py
# Data clean masuk server/postgres
python app/jobs/tiktok/process.py

# NOTED: Pipeline schedule per 7 hari untuk tiktok dan instagram
python app/jobs/scheduler.py 


# TEST SENTIMENT & REGION
python scripts/test_sentiment_region.py
# TEST GENDER
python -m scripts.test_gender
# TEST AGE
python -m scripts.test_age

# LABELING ALL (sentiment, region, age, dan gender)
python app/jobs/labeling/label_all.py

# RECOMENDATION ENGINE
# NOTE: Rule-Based + Insight-Based + Linear Regression 


# NOTE: Ada penambahakan field pada tiktok_comments dan instagram_comments dengan nama field (language_code dan language)
