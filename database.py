
import mysql.connector
from datetime import datetime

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

def save_order(cart,order_id,customer_name):
    conn = connect_db()
    cursor = conn.cursor()
    try:
        total=0
        for items,details in cart.items():
            price=details["price"]
            quantity=details["quantity"]
            total+=price*quantity
        current_time = datetime.now()
        query="""
        INSERT INTO orders(order_id,customer_name,order_date,grand_total,status)
        VALUES(%s, %s, %s ,%s ,%s)  
        """
        values = (order_id, customer_name,current_time, total, "Pending")
        cursor.execute(query, values)
        for items, details in cart.items():
            item_id = details["item_id"]
            price = details["price"]
            quantity = details["quantity"]

            item_query = """
            INSERT INTO order_items
            (order_id, item_id, price_at_purchase, quantity)
            VALUES (%s, %s, %s, %s)
            """

            item_values = (order_id,item_id, price, quantity)

            cursor.execute(item_query, item_values)
        conn.commit()
        return True
    # except Exception as e:
    #     conn.rollback()
    #     print("order could not be saved:",e)
    #     return False
    finally:
        cursor.close()
        conn.close()


