from pg_client import client

USER_ID = 1

def test_row_level_locking():
    conn = client()
    cursor = conn.cursor()

    for _ in range(10000):

        cursor.execute("SELECT counter FROM user_counter WHERE user_id = %s FOR UPDATE", (USER_ID, ))
        counter = cursor.fetchone()[0]
        counter += 1
        cursor.execute("UPDATE user_counter SET counter = %s WHERE user_id = %s", (counter, USER_ID))
        conn.commit()

    cursor.close()
    conn.close()

