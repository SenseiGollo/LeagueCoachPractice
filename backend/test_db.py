import psycopg2
import os
from dotenv import load_dotenv

#test database connection
load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")

try:
    conn = psycopg2.connect(DATABASE_URL)
    cur = conn.cursor()
    cur.execute("SELECT version();")
    version = cur.fetchone()
    print("✅ Connected! Postgres version:", version[0])
    conn.close()
except Exception as e:
    print("Connection failed:", e)
