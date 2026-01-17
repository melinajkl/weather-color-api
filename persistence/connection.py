
import mariadb
from contextlib import contextmanager

@contextmanager
def get_connection():
    conn = mariadb.connect(
        host="127.0.0.1",
        port=3306,
        user="root",
        password="my-secret-pw",
        database="colorschemes"
    )
    try:
        yield conn
        conn.commit()
    except:
        conn.rollback()
        raise
    finally:
        conn.close()
