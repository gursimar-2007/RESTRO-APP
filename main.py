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
restaurant = restro()
display_menu()
food_cat(restaurant.cart, restaurant.order_id, receipt)
receipt(restaurant.cart, restaurant.order_id)