from fastapi import FastAPI
from threading import Lock
import psycopg2
import os


app = FastAPI()
lock = Lock()


DB_HOST = os.getenv("DB_HOST", "localhost")
DB_NAME = os.getenv("DB_NAME", "counterdb")
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASS = os.getenv("DB_PASS", "1234")

connection_DB = psycopg2.connect(dbname=DB_NAME, user=DB_USER, password=DB_PASS, host=DB_HOST)

cur = connection_DB.cursor()

@app.get("/inc")
def increment():
    with lock:
        cur.execute("UPDATE counter SET value = value+1 WHERE id = 1;")
        connection_DB.commit()
        return {"status": "ok"}

@app.get("/count")
def get_count():
    cur.execute("SELECT value FROM counter WHERE id = 1;")
    return {"count": cur.fetchone()[0]}
