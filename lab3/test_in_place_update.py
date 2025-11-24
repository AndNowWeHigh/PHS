from pg_client import client

USER_ID = 1

def test_in_place_update():
    conn = client()
    cursor = conn.cursor()

    for _ in range(10000):
        cursor.execute("UPDATE user_counter SET counter = counter + 1 WHERE user_id = %s", (USER_ID, ))
        conn.commit()

    cursor.close()
    conn.close()
