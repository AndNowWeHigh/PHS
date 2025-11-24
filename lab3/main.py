from multiprocessing import Process
import time


from test_lost_update import increment_lost_update
from test_serializable_update import test_serializable_update
from test_in_place_update import test_in_place_update
from test_row_level_locking import test_row_level_locking
from test_optimistic_concurrency_control import test_optimistic_concurrency_control
from pg_client import client

THREADS = 10
ITER = 10_000
LIST_TEST = [test_optimistic_concurrency_control]
USER_ID = 1



if __name__ == '__main__':
    conn = client()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO user_counter (user_id, counter, version)
        VALUES (%s, 0, 0)
        ON CONFLICT (user_id) DO NOTHING
    """, (USER_ID,))
    conn.commit()

    cursor.execute("UPDATE user_counter SET counter = 0 WHERE user_id = %s", (USER_ID,))
    conn.commit()

    cursor.close()
    conn.close()

    for test_name in LIST_TEST:
        # кидаємо значення перед наступним тестом
        conn = client()
        cursor = conn.cursor()
        cursor.execute("UPDATE user_counter SET counter = 0 WHERE user_id = 1")
        conn.commit()
        cursor.close()
        conn.close()


        processes = []
        start_time = time.time()

        for _ in range(THREADS):
            # створює новий процес із своїм GIL
            p = Process(target=test_name)
            # запускається процес і він працює паралельно
            p.start()
            # додає новий процес щоб потім дочекатися завершення
            processes.append(p)

        for p in processes:
            # чекає заваршення кожного процес
            p.join()

        total_time = time.time() - start_time

        conn = client()
        cursor = conn.cursor()
        cursor.execute("SELECT counter FROM user_counter WHERE user_id = 1")
        result = cursor.fetchone()[0]

        print("+++++++++++++++++++++++++++++++++++++++++")
        print(f"TEST: {test_name.__name__}")
        print(f"Очікуване значення: {THREADS * ITER}")
        print(f"Що отримали насправді: {result}")
        print(f"Втрати: {THREADS * ITER - result}")
        print(f"ЧАС: {total_time:.2f} c")
        print("+++++++++++++++++++++++++++++++++++++++++")
