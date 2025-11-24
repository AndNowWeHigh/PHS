from common import create_client, run_threads

N = 10000
THREADS = 10


def main_4():
    client = create_client()
    atomic = client.cp_subsystem.get_atomic_long("my_atomic_counter").blocking()

    # ініціалізація
    atomic.set(0)

    def worker():
        for _ in range(N):
            # атомарна операція на стороні сервера (CP subsystem)
            atomic.increment_and_get()


    duration = run_threads(worker, THREADS)
    final = atomic.get()
    print("OPTIMISTIC final:", final, "expected:", THREADS * N, "time:", duration)
    client.shutdown()


if __name__ == '__main__':
    main_4()