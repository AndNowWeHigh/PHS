from pymongo import MongoClient, WriteConcern
from concurrent.futures import ThreadPoolExecutor
from time import time
import sys

# COnfig
MONGO_URI = "mongodb://mongo1:27017,mongo2:27017,mongo3:27017/?replicaSet=rs0"

DB_NAME = 'testDB'
COLLECTION_NAME = "likesCounter"
NUM_CLIENTS = 10
INCREMENTS_PER_CLIENT = 10000

def increment_likes(write_concern):
    """Запускає інкременти лайків"""
    client = MongoClient(MONGO_URI)
    db = client[DB_NAME]
    coll = db[COLLECTION_NAME].with_options(write_concern=WriteConcern(w=write_concern))

    start = time()
    for _ in range(INCREMENTS_PER_CLIENT):
        coll.find_one_and_update(
            {"_id": "post1"},
            {"$inc": {"likes": 1}}
        )
    end = time()

    print(f"[WC = {write_concern}] ЧАС: {end-start:.2f}c")

def run_experiment(write_concern):
    if write_concern == '1':
        write_concern = int(write_concern)
    print(f"++++++ ПОЧАТОК експерименту {write_concern} ++++++")

    # перезапуск лічильника
    client = MongoClient(MONGO_URI)
    db = client[DB_NAME]
    coll = db[COLLECTION_NAME]
    coll.update_one({"_id": "post1"}, {"$set": {"likes": 0}})

    start_r = time()
    with ThreadPoolExecutor(max_workers=NUM_CLIENTS) as ex:
        futures = [ex.submit(increment_likes, write_concern) for _ in range(NUM_CLIENTS)]
        for future in futures:
            future.result()
    end_r = time()

    final_value = coll.find_one({"_id": "post1"})["likes"]

    print(f"++++++ КІНЕЦЬ експерименту [WC = {write_concern}] за {end_r-start_r:.2f}с ++++++")
    print(f"ФІНАЛЬ кількість likes: {final_value}\n")
    print('-'*60)

if __name__ == "__main__":
    wc = sys.argv[1]
    run_experiment(wc)

