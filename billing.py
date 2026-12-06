from decimal import Decimal
import random
import string
from datetime import datetime
import time
import sys

def slow_print(text, delay=0.035):
    for char in str(text):
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()
def id_maker():
    id_alpha=random.choice(string.ascii_uppercase)
    id_num=random.randint(100,999)
    return f"{id_alpha}{id_num}"
    pass
# def receipt(cart,order_id):
#     time = datetime.now()
#     total = 0
#     print("="*60)
#     print("HAMERZZZ")
#     print(time)
#     print(f"{"-"*10}{order_id}{"-"*10}")
#     print("-"*60)
#     total = Decimal("0.00") 
#     for items, details in cart.items():
#         price = details["price"]
#         quantity = details["quantity"]
#         subtotal = price * quantity
#         total += subtotal
#         print(f"{items:<30} {quantity:<5} ₹{price:<8} ₹{subtotal}")
#     gst = total * Decimal("0.025")
#     grand_total = total + (2 * gst)
#     print("-"*60)
#     print(f"TOTAL: ₹{total}")
#     print(f"CGST @2.5%: ₹{gst}")
#     print(f"SGST @2.5%: ₹{gst}")
#     print(f"GRAND TOTAL: ₹{grand_total}")    
def receipt(cart, order_id):
    current_time = datetime.now()
    total = Decimal("0.00")

    slow_print("=" * 60)
    slow_print("                    HAMERZZZ")
    slow_print(f"Date: {current_time}")
    slow_print(f"{'-' * 10}{order_id}{'-' * 10}")
    slow_print("-" * 60)

    slow_print(f"{'ITEM':<30} {'QTY':<5} {'PRICE':<10} {'SUBTOTAL'}")
    slow_print("-" * 60)

    for items, details in cart.items():
        price = details["price"]
        quantity = details["quantity"]
        subtotal = price * quantity
        total += subtotal

        slow_print(
            f"{items:<30} {quantity:<5} ₹{price:<10} ₹{subtotal}"
        )

    gst = total * Decimal("0.025")
    grand_total = total + (2 * gst)

    slow_print("-" * 60)
    slow_print(f"TOTAL: ₹{total}")
    slow_print(f"CGST @2.5%: ₹{gst}")
    slow_print(f"SGST @2.5%: ₹{gst}")
    slow_print(f"GRAND TOTAL: ₹{grand_total}")

    slow_print("=" * 60)
    slow_print("          THANK YOU FOR ORDERING!")
    slow_print("=" * 60)