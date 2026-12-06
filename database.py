
import mysql.connector

def connect_db():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="gursimar534@",
        database="restaurant_db"
    )

    return conn
def get_categories():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT DISTINCT category FROM menu")
    categories=cursor.fetchall()
    cursor.close()
    conn.close()
    return categories
def get_food(category):
    conn=connect_db()
    cursor=conn.cursor()
    cursor.execute("SELECT item_id, item_name, price FROM menu WHERE category = %s",
                   (category,)
                   )
    items=cursor.fetchall()
    cursor.close()
    conn.close()
    return items
def insert_menu(category, item_name, price):
    conn = connect_db()
    cursor = conn.cursor()

    query = """
    INSERT INTO menu (category, item_name, price)
    VALUES (%s, %s, %s)
    """

    cursor.execute(query, (category, item_name, price))

    conn.commit()
    cursor.close()
    conn.close()

    print("MENU ITEM ADDED SUCCESSFULLY!")
def get_menu():
        conn=connect_db()
        cursor=conn.cursor()
        cursor.execute("SELECT category, item_name, price From menu")
        result=cursor.fetchall()
        cursor.close()
        conn.close()
        return result
        