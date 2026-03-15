import psycopg2

def get_connection():

    conn = psycopg2.connect(
        host="localhost",
        database="spam_detection",
        user="postgres",
        password="password"
    )

    return conn