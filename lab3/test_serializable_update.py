from pg_client import client

USER_ID = 1

def test_serializable_update():
    conn = client()
    conn.set_session(isolation_level='SERIALIZABLE')
    cursor = conn.cursor()

    for _ in range(10000):
        while True:
            try:
                cursor.execute("SELECT counter FROM user_counter WHERE user_id = %s", (USER_ID,))
                counter = cursor.fetchone()[0]
                counter += 1
                cursor.execute("UPDATE user_counter SET counter = %s WHERE user_id = %s", (counter, USER_ID))
                conn.commit()
                break
            except Exception:
                conn.rollback()  # при конфлікті повторюємо транзакцію

    cursor.close()
    conn.close()
