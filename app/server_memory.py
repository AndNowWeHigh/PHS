from fastapi import FastAPI
from threading import Lock

app = FastAPI()
lock = Lock()

# Лічильник
counter = {"value": 0}


@app.get('/inc')
def increment():
    with lock:
        counter["value"] += 1
        return {"status": "ok"}

@app.get("/count")
def get_count():
    return {"count": counter["value"]}




