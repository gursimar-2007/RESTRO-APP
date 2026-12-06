import random
import string
from datetime import datetime
from database import connect_db
from decimal import Decimal
from cartier import display_cart,add_to_cart,remove_from_cart
from foodchooser import food_cat
# restaurant=restro()
class restro:
    def __init__(self):
        self.cart={}
        self.order_id = self.id_maker() 
    def display_menu(self):
        conn=connect_db()
        cursor=conn.cursor()
        cursor.execute("SELECT category, item_name, price From menu")
        result=cursor.fetchall()
        print("DATABASE RESULT:", result)
        print("NUMBER OF ROWS:", len(result))
        print("="*60)
        print("A-LA-CARTE".ljust(45), "PRICE")
        print("="*60)
        for category,item,price in result:
            print(f"{category}: {item:<35} {price}")
        cursor.close()
        conn.close()
    def insert_menu(self):
        conn = connect_db()
        cursor = conn.cursor()
        query = """
        INSERT INTO menu (category, item_name, price)
        VALUES (%s, %s, %s)
        """
        for category, food in self.food_categories.items():
            for item, price in food.items():
                cursor.execute(query, (category, item, price))
        conn.commit()
        print("MENU INSERTED SUCCESSFULLY!")
        cursor.close()
        conn.close()
    def id_maker(self):
        id_alpha=random.choice(string.ascii_uppercase)
        id_num=random.randint(100,999)
        return f"{id_alpha}{id_num}"
    def foodie(self):
        food_cat()
    def get_categories(self):
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute("SELECT DISTINCT category FROM menu")
        categories=cursor.fetchall()
        cursor.close()
        conn.close()
        return categories
    def get_food(self,category):
        conn=connect_db()
        cursor=conn.cursor()
        cursor.execute("SELECT item_id, item_name, price FROM menu WHERE category = %s",
                       (category,)
                       )
        items=cursor.fetchall()
        cursor.close()
        conn.close()
        return items
    def receipt(self):
        time = datetime.now()
        total = 0
        print("="*60)
        print("HAMERZZZ")
        print(time)
        print(f"{"-"*10}{self.order_id}{"-"*10}")
        print("-"*60)
        total = Decimal("0.00") 
        for items, details in self.cart.items():
            price = details["price"]
            quantity = details["quantity"]
            subtotal = price * quantity
            total += subtotal
            print(f"{items:<30} {quantity:<5} ₹{price:<8} ₹{subtotal}")
        gst = total * Decimal("0.025")
        grand_total = total + (2 * gst)
        print("-"*60)
        print(f"TOTAL: ₹{total}")
        print(f"CGST @2.5%: ₹{gst}")
        print(f"SGST @2.5%: ₹{gst}")
        print(f"GRAND TOTAL: ₹{grand_total}")    
restaurant = restro()
# restaurant.insert_menu()
print(restaurant.get_categories())
restaurant.display_menu()
food_cat(
    restaurant.cart,
    restaurant.order_id,
    restaurant.get_categories,
    restaurant.get_food,
    restaurant.receipt
)