from common import create_client, run_threads

N = 10000
THREADS = 10
KEY = 'counter'

def main_3():
    client = create_client()
    imap = client.get_map("mymap").blocking()

    # ініціалізація
    imap.put(KEY, 0)

    # виберемо наявний метод replace_if_same | replace
    replace_if_same = getattr(imap, "replace_if_same", None)
    # деякі версії клієнта мають replace(key, old, new) for CAS
    replace_method = replace_if_same or getattr(imap, "replace", None)

    if replace_method is None:
        raise RuntimeError("НЕ знайдено на карті прохі відповідного методу заміни")

    def worker():
        for _ in range(N):
            while True:
                old = imap.get(KEY) or 0
                # Викликемо доступний CAS-метод
                ok = False

                if replace_if_same:
                    ok = imap.replace_if_same(KEY, old, old+1)
                else:
                    ok = imap.replace(KEY, old, old+1)
                if ok:
                    break


    duration = run_threads(worker, THREADS)
    final = imap.get(KEY)
    print("OPTIMISTIC final:", final, "expected:", THREADS * N, "time:", duration)
    client.shutdown()

if __name__ ==  '__main__':
    main_3()