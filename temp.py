from ui import welcome_screen, show_categories, show_menu

welcome_screen()

show_categories(["pizza", "burger", "wraps", "momos"])

show_menu([
    (1, "pepperoni", 250),
    (2, "farmhouse", 260),
    (3, "margherita", 150)
])