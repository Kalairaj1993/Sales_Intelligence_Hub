import psycopg2

def get_connection():
    conn = psycopg2.connect(
        host="localhost",
        database="sales_management",
        user="postgres",
        password="8098086631",
        port="5432"
    )
    return conn