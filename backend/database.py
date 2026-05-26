import psycopg2

conn = psycopg2.connect(
    host="localhost",
    database="library_db",
    user="postgres",
    password="123456",
    port=5432
)

cur = conn.cursor()

def get_connection():
    return conn, cur