import psycopg2 as pg
def client():
    conn = pg.connect(
        host='localhost',
        port=5433,
        dbname='lab3',
        user='pg-user',
        password='pg-password-lab3-hehe'
    )
    conn.autocommit = False

    return conn

