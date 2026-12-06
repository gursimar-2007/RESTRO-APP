import random
import string
from datetime import datetime
from database import connect_db,get_food,get_categories,insert_menu,get_menu
from decimal import Decimal
from cartier import display_cart,add_to_cart,remove_from_cart
from foodchooser import food_cat
from menudisplayer import display_menu
from billing import id_maker, receipt
# restaurant=restro()
class restro:
    def __init__(self):
        self.cart={}
        self.order_id = id_maker() 
    # receipt(self.cart, self.order_id)
#     def id_maker(self):
#         id_alpha=random.choice(string.ascii_uppercase)
#         id_num=random.randint(100,999)
#         return f"{id_alpha}{id_num}"  
#     def receipt(self):
#         time = datetime.now()
#         total = 0
#         print("="*60)
#         print("HAMERZZZ")
#         print(time)
#         print(f"{"-"*10}{self.order_id}{"-"*10}")
#         print("-"*60)
#         total = Decimal("0.00") 
#         for items, details in self.cart.items():
#             price = details["price"]
#             quantity = details["quantity"]
#             subtotal = price * quantity
#             total += subtotal
#             print(f"{items:<30} {quantity:<5} ₹{price:<8} ₹{subtotal}")
#         gst = total * Decimal("0.025")
#         grand_total = total + (2 * gst)
#         print("-"*60)
#         print(f"TOTAL: ₹{total}")
#         print(f"CGST @2.5%: ₹{gst}")
#         print(f"SGST @2.5%: ₹{gst}")
#         print(f"GRAND TOTAL: ₹{grand_total}")    
restaurant = restro()
display_menu()
food_cat(restaurant.cart, restaurant.order_id, receipt)
receipt(restaurant.cart, restaurant.order_id)