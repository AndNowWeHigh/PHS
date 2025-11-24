from pg_client import client

USER_ID = 1


def test_optimistic_concurrency_control():
	conn = client()
	cursor = conn.cursor()

	for _ in range(10000):
		while True:
			cursor.execute("SELECT counter, version FROM user_counter WHERE user_id = %s", (USER_ID,))
			row = cursor.fetchone()
			counter, version = row[0], row[1]

			counter += 1
			cursor.execute("UPDATE user_counter SET counter = %s, version = %s WHERE user_id = %s AND version = %s", (counter, version + 1, USER_ID, version))
			conn.commit()

			if cursor.rowcount > 0:
				break

	cursor.close()
	conn.close()

