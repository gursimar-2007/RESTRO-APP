from decimal import Decimal
def display_cart(cart,order_id):
        if not cart:
            print("nothing in cart")
            return
        total=0
        print(f"order id:{order_id}")
        print("="*60)
        print("cart")
        total = Decimal("0.00")
        for items,details in cart.items():
            price=details["price"]
            quantity=details["quantity"]
            subtotal=price*quantity
            print(f"{items:<10}: {quantity:<10} x ₹{price:<10} = ₹{subtotal:<10}")
            total += subtotal 
        # self.quantity=quantity
        gst = total * Decimal("0.025")
        print("="*60)
        total += 2*gst
        print("="*60)
        print(f"CGST-₹{gst}")
        print(f"SGST-₹{gst}")
        print("="*60)
        print(f"Grand Total: ₹{total}")
# def add_to_cart(cart, item_id,item, price):
#         if item in self.cart:
#             self.cart[item]["quantity"] += 1
#         else:
#             self.cart[item] = {
#                 "item_id":item_id,
#                 "price": price,
#                 "quantity": 1
#             }
# def remove_from_cart(self):
#         if not self.cart:
#             print("you cart is emptyy")
#             return
#         self.display_cart()
#         item=input("enter the item you want to remove").lower()
#         if item in self.cart:
#             del self.cart[item]
#             print(f"{item} has been removed from the cart")
#         else:
#             print(f"item not found in cart")
#         if item in self.cart:
#             self.cart[item]["quantity"] += 1
#         else:
#             self.cart[item] = {
#                 "item_id":item_id,
#                 "price": price,
#                 "quantity": 1
#             }