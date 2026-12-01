
import mysql.connector

def connect_db():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="gursimar534@",
        database="restaurant_db"
    )

    return conn
