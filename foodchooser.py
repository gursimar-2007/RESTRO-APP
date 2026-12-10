from cartier import add_to_cart,remove_from_cart,display_cart
from database import get_food,get_categories,save_order
from autocorrect import autocorrect
def food_cat(cart, order_id,receipt,customer_name):
    # cart=[]
    while True:
        categories = get_categories()
        available_categories = [category[0] for category in categories]
        
        choice = input("What do you want to eat today? ").strip().lower()
        
        if choice == 'q':
            if cart:
                if save_order(cart, order_id,customer_name):
                    receipt(cart, order_id,customer_name)
                    cart.clear()
                else:
                    print("Order could not be saved. Your cart is still available.")
            else:
                print("Your cart is empty.")
        
            print("Thank you for choosing our restro")
            break
        
        choice = autocorrect(choice, available_categories)
        
        if choice is None:
            print("Category not recognised!")
            continue
        

        items = get_food(choice)

        if not items:
            print("No items available in this category.")
            continue

        print(f"Available {choice}s:")

        for i, (item_id, item, price) in enumerate(items, start=1):
            print(f"{i}. {item} - ₹{price}")

        try:
            food_chc = int(input("Enter the index number of the food you want: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if food_chc < 1 or food_chc > len(items):
            print("Please enter a correct index.")
            continue

        item_id, item, price = items[food_chc - 1]

        print(f"You selected {item} and the price is ₹{price}. Added to cart.")

        add_to_cart(cart, item_id, item, price)

        again = input(
            "1. ENTER V TO SHOW CART\n"
            "2. ENTER Q TO CHECKOUT\n"
            "3. ENTER D TO DELETE ANYTHING\n"
            "4. ENTER ANY OTHER KEY TO CONTINUE\n"
        ).lower()

        if again == 'q':
            if save_order(cart, order_id,customer_name):
                receipt(cart, order_id,customer_name)
                cart.clear()
            else:
                print("Order could not be saved. Your cart is still available.")
            break

        elif again == 'v':
            display_cart(cart, order_id)

        elif again == 'd':
            remove_from_cart(cart, order_id)

        else:
            print("sorry we dont have this thing in our menu yet feel free to call the restro to make this")