from cassandra.cluster import Cluster
from cassandra.query import SimpleStatement
from cassandra import ConsistencyLevel
import threading
import time


N_CLIENTS = 10
N_UPDATES = 10000
POST_ID = "post1"

cluster = Cluster(["127.0.0.2", "127.0.0.3", "127.0.0.4"])
session = cluster.connect()



session.execute("""
CREATE KEYSPACE IF NOT EXISTS lab5
WITH replication = {'class': 'SimpleStrategy', 'replication_factor': 3}
""")

session.set_keyspace("lab5")

session.execute("""
CREATE TABLE IF NOT EXISTS likes_counter (
    id text PRIMARY KEY,
    likes counter
)
""")

# reset counter
session.execute(f"DELETE FROM likes_counter WHERE id='{POST_ID}'")



def worker(consistency):
    stmt = SimpleStatement(
        f"UPDATE likes_counter SET likes = likes + 1 WHERE id='{POST_ID}'",
        consistency_level=consistency
    )
    for _ in range(N_UPDATES):
        session.execute(stmt)



def run_test(consistency, label):
    print(f"\n=== Running test with CL={label} ===")

    # reset counter before test
    session.execute(f"DELETE FROM likes_counter WHERE id='{POST_ID}'")

    threads = []
    t0 = time.time()

    for _ in range(N_CLIENTS):
        th = threading.Thread(target=worker, args=(consistency,))
        th.start()
        threads.append(th)

    for th in threads:
        th.join()

    t1 = time.time()


    res = session.execute(
        f"SELECT likes FROM likes_counter WHERE id='{POST_ID}'"
    ).one().likes

    print(f"Time: {t1 - t0:.3f}s")
    print(f"Expected: {N_CLIENTS * N_UPDATES}")
    print(f"Actual:   {res}")

run_test(ConsistencyLevel.ONE, "ONE")
run_test(ConsistencyLevel.QUORUM, "QUORUM")
