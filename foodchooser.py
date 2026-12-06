from cartier import add_to_cart,remove_from_cart,display_cart
from database import get_food,get_categories
from autocorrect import autocorrect
def food_cat(cart, order_id,receipt):
    # cart=[]
    while True:
        categories = get_categories()
        available_categories = [category[0] for category in categories]
        choice = input("What do you want to eat today? ").lower()

        categories = get_categories()

        # Convert database tuples into a simple list of strings
        categories = [category[0] for category in categories]

        choice = autocorrect(choice, categories)

        if choice is None:
            print("Category not recognised!")
            continue
        if (choice=='q'):
            print("thankyou for choosing our restro")
            break
        choice=choice.lower()    
        categories = get_categories()
        items = get_food(choice)
        if choice in available_categories:
            items=get_food(choice)
            print(f"Availaible {choice}s:")
            for i, (item_id, item, price) in enumerate(items, start=1):
                print(f"{i}. {item} - ₹{price}")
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
                if(again=='q'):
                    print("thankyou for coming to the restro")
                    receipt(cart, order_id)
                    break
                elif(again=='v'):
                    display_cart(cart,order_id)
                elif(again=='d'):
                    remove_from_cart(cart,order_id)
        else:
            print("sorry we dont have this thing in our menu yet feel free to call the restro to make this")