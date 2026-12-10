
from database import insert_menu, get_menu

# menu_items = [
#     # Pizzas
#     # ("pizza", "pepperoni", 250),
#     # ("pizza", "farmhouse", 260),
#     ("pizza", "pineapple", 280),
#     ("pizza", "margherita", 150),
#     ("pizza", "cheese burst", 290),

#     # Burgers
#     ("burger", "peri peri veg whopper", 140),
#     ("burger", "Veg makhani burst", 120),
#     ("burger", "peri peri cheese burger", 160),

#     # Wraps
#     ("wraps", "hot garlic wrap", 160),
#     ("wraps", "chicken wrap", 180),
#     ("wraps", "spicy chicken chipotle", 130),
#     ("wraps", "triple egg wrap", 199),

#     # Momos
#     ("momos", "hot steaming", 130),
#     ("momos", "hot spicy fried", 150),
#     ("momos", "tandoori momos", 120),
# ]

for category, item, price in menu_items:
    insert_menu(category, item, price)

print("Menu population completed!")
print(get_menu())
