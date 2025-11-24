import time
from concurrent.futures import ThreadPoolExecutor
import hazelcast

HZ_MEMBERS = ['hz1:5701', 'hz2:5701', 'hz3:5701']

def create_client():
    """"
    Повертає HazelcastClient з налаштованими членами кластера
    """
    client = hazelcast.HazelcastClient(
        cluster_name="dev",
        cluster_members=HZ_MEMBERS
    )
    return client

def run_threads(fn, n_threads=10):
    start = time.perf_counter()
    with ThreadPoolExecutor(max_workers=n_threads) as ex:
        futures = [ex.submit(fn) for _ in range(n_threads)]
        for f in futures:
            f.result()
    end = time.perf_counter()
    return end - start













