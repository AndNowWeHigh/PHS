from common import create_client, run_threads

N = 10000
THREADS = 10
KEY = 'counter'

def main_1():
    client = create_client()
    imap = client.get_map("mymap").blocking()

    # ініціалізація
    imap.put(KEY, 0)
    def worker():
        for _ in range(N):
            v = imap.get(KEY) or 0
            imap.put(KEY, v + 1)

    duration = run_threads(worker, THREADS)
    final = imap.get(KEY)
    print("NAIVE MAP final:", final, "expected:", THREADS * N, "time:", duration)
    client.shutdown()

if __name__ ==  '__main_1__':
    main_1()
