import time
import requests
import multiprocessing as mp

URL="http://localhost:8080/inc"

def worker(n_requests):
    for _ in range(n_requests):
        requests.get(URL)

def meansure_load(n_clients=1, n_requests_per_client=10000):
    processes = []
    start = time.time()

    for _ in range(n_clients):
        pr = mp.Process(target=worker, args=(n_requests_per_client, ))
        pr.start()
        processes.append(pr)

    for pr in processes:
        pr.join()

    end = time.time()
    total_requests = n_clients * n_requests_per_client
    total_time = end - start
    throughput = total_requests / total_time
    print(f"Kлієнтів: {n_clients}, запитів: {total_requests}")
    print(f"Час: {total_time:.2f}c, Пропускна здатність: {throughput:.2f} requests/s")

if __name__ == "__main__":
    for clients in [1, 2, 5, 10]:
        meansure_load(clients, 10000)


