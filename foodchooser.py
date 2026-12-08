from cartier import add_to_cart,remove_from_cart,display_cart
from database import get_food,get_categories,save_order
from autocorrect import autocorrect
def food_cat(cart, order_id,receipt,save_order):
    # cart=[]
    while True:
        categories = get_categories()
        available_categories = [category[0] for category in categories]
        
        choice = input("What do you want to eat today? ").strip().lower()
        
        if choice == 'q':
            if cart:
                if save_order(cart, order_id):
                    receipt(cart, order_id)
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
        if choice in available_categories:
            items=get_food(choice)
            print(f"Availaible {choice}s:")
            for i, (item_id, item, price) in enumerate(items, start=1):
                print(f"{i}. {item} - ₹{price}")
            food_names = [item[1] for item in items]
            food_choice = input("Enter the food item you want: ").strip().lower()
            food_choice = autocorrect(food_choice, food_names)
            if food_choice is None:
                print("Food item not recognised!")
                continue
            # Find the complete database record
            selected_item = next(
                item for item in items if item[1] == food_choice
            )

            item_id, item, price = selected_item
            try:
                food_chc=int(input("enter the index number of the food you want to order"))
            except:
                print("please enter the index number of food item ")
                continue
            item=item
            print("please enter q to quit whenever you want")
            if (food_chc>i or food_chc<=0):
                print("please enter a correct index")
            else:
                item_id,item,price=items[food_chc-1]
                print(f"you selected {item} and the price is {price} and has been added to cart")
                add_to_cart(cart,item_id,item, price)
                again=input("1.ENTER V TO SHOW CART\n2. ENTER Q TO QUIT\n3. ENTER D TO DELETE ANYTHING\n4. ENTER ANY OTHER KEY TO CONTINUE\n").lower()            
                if again == 'q':
                    if save_order(cart, order_id):
                        receipt(cart, order_id)
                        cart.clear()
                    else:
                        print("Order could not be saved. Your cart is still available.")
                    break
                elif(again=='v'):
                    display_cart(cart,order_id)
                elif(again=='d'):
                    remove_from_cart(cart,order_id)
        else:
            print("sorry we dont have this thing in our menu yet feel free to call the restro to make this")