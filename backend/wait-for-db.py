import time
import pymysql
import os

DB_HOST = os.getenv("MYSQL_HOST", "mysql")
DB_USER = os.getenv("MYSQL_USER", "root")
DB_PASSWORD = os.getenv("MYSQL_PASSWORD", "Anup123")
DB_NAME = os.getenv("MYSQL_DATABASE", "ecommerce_db")
DB_PORT = int(os.getenv("MYSQL_PORT", 3306))

while True:
    try:
        connection = pymysql.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME,
            port=DB_PORT
        )

        print("MySQL is ready!")
        connection.close()
        break

    except Exception as e:
        print("Waiting for MySQL...", e)
        time.sleep(5)