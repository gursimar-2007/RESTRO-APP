from menudisplayer import display_menu
from foodchooser import food_cat
from billing import id_maker,receipt

class restro:
    def __init__(self):
        self.cart = {}
        self.order_id = id_maker()

restaurant = restro()
customer_name=input("enter your name").strip()
display_menu()
food_cat(restaurant.cart, restaurant.order_id, receipt,customer_name)