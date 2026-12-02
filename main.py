import random
import string
from datetime import datetime
from database import connect_db
from decimal import Decimal
# restaurant=restro()
class restro:
    def __init__(self):
        self.cart={}
        self.order_id = self.id_maker()
        self.food_categories={
                    "pizza":{"pepperoni":250,
                    "farmhouse":260,
                    "pineapple":280,
                    "margherita":150
                    },
                    "burger":{"peri peri veg whopper":140
                              ,"Veg makhani burst":120,
                              "peri peri cheese burger":160
                            },
                    "wraps":{
                        "hot garlic wrap":160,
                        "chicken wrap":180,
                        "spicy chicken chipotle":130,
                        "triple egg wrap":199
                        },
                    "momos":{"hot steaming":130
                             ,"hot spicy fried":150
                             ,"tandoori momos":120
                            }
                }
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
    def food_cat(self):
        # cart=[]
        while True:
            categories = self.get_categories()
            available_categories = [category[0] for category in categories]
            any_choice=input("what do you wanna eat today")
            if (any_choice=='q'):
                print("thankyou for choosing our restro")
                break
            self.choice=any_choice.lower()    
            if self.choice in available_categories:
                items=self.get_food(self.choice)
                print(f"Availaible {self.choice}s:")
                for i, (item, price) in enumerate(items, start=1):
                    print(f"{i}. {item} - ₹{price}")
                try:
                    food_chc=int(input("enter the index number of the food you want to order"))
                except:
                    print("please enter the index number of food item ")
                self.item=item
                print("please enter q to quit whenever you want")
                if (food_chc>i or food_chc<=0):
                    print("please enter a correct index")
                else:
                    item,price=items[food_chc-1]
                    print(f"you selected {item} and the price is {price} and has been added to cart")
                    self.add_to_cart(item, price)
                    again=input("1.ENTER V TO SHOW CART\n2. ENTER Q TO QUIT\n3. ENTER D TO DELETE ANYTHING\n4. ENTER ANY OTHER KEY TO CONTINUE\n").lower()            
                    if(again=='q'):
                        print("thankyou for coming to the restro")
                        self.receipt()
                        break
                    elif(again=='v'):
                        self.display_cart()
                    elif(again=='d'):
                        self.remove_from_cart()
            else:
                print("sorry we dont have this thing in our menu yet feel free to call the restro to make this")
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
        cursor.execute("SELECT item_name, price FROM menu WHERE category = %s",
                       (category,)
                       )
        items=cursor.fetchall()
        cursor.close()
        conn.close()
        return items
    def display_cart(self):
        if not self.cart:
            print("nothing in cart")
            return
        total=0
        print(f"order id:{self.order_id}")
        print("="*60)
        print("cart")
        for items,details in self.cart.items():
            price=details["price"]
            quantity=details["quantity"]
            subtotal=price*quantity
            print(f"{items:<10}: {quantity:<10} x ₹{price:<10} = ₹{subtotal:<10}")
            total += subtotal 
        # self.quantity=quantity
        total = Decimal("0.00")
        gst = total * Decimal("0.025")
        print("="*60)
        total += 2*gst
        print("="*60)
        print(f"CGST-₹{gst}")
        print(f"SGST-₹{gst}")
        print("="*60)
        print(f"Grand Total: ₹{total}")
    def add_to_cart(self, item, price):
        if item in self.cart:
            self.cart[item]["quantity"] += 1
        else:
            self.cart[item] = {
                "price": price,
                "quantity": 1
            }
    def remove_from_cart(self):
        if not self.cart:
            print("you cart is emptyy")
            return
        self.display_cart()
        item=input("enter the item you want to remove").lower()
        if item in self.cart:
            del self.cart[item]
            print(f"{item} has been removed from the cart")
        else:
            print(f"item not found in cart")
    def receipt(self):
        time = datetime.now()
        total = 0
        print("="*60)
        print("HAMERZZZ")
        print(time)
        print(f"{"-"*10}{self.order_id}{"-"*10}")
        print("-"*60)
        for items, details in self.cart.items():
            price = details["price"]
            quantity = details["quantity"]
            subtotal = price * quantity
            total += subtotal
            print(f"{items:<30} {quantity:<5} ₹{price:<8} ₹{subtotal}")
        total = Decimal("0.00")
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
restaurant.food_cat()
