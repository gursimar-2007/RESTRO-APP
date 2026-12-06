from database import get_menu
def display_menu():
    result=get_menu()
    print("="*60)
    print("A-LA-CARTE".ljust(45), "PRICE")
    print("="*60)
    for category, item, price in result:
        print(f"{category}: {item:<35} {price}")