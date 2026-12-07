inventory = ["laptop", "phones", "headphones", "speakers", "key board", "consoles"]
cart = []
total_spent = 0.0
store is open = True
while store_is_open == True:
    print("\n === TECH STORE MANAGEMENT CONSOLE ===")
    print("1. view store inventory")
    print("2. add item to cart")
    print("3. remove item from cart")
    print("4. view cart & check out")
    print("5. exit store")
    choice = input(" select an option (1-5):")
    if choice == "1":
        print("\n--- AVALIABLE INVENTORY---")
        for item in inventory:
            print(f"-{item}")
    elif choice == "2":
        item_to_add = input("enter item name to add to cart:")
        if item_to_add in inventory:
            cart.append(item_to_add)
            print(f"Successfully added {item_to_add} to you cart")
        else:
            print("Sorry, that item is not avaliable in our inventory.")
    elif choice == "3":
        item_to_remove = input("enter item to remove from cart:")
        if item_to_remove in cart:
            cart.append(item_to_remove)
            print(f"successfully{item_to_remove} from your cart")
        else:
            print(f"{item_to_remove} is not in your cart!")
    elif choice == "4":
        print("\n--- YOUR SHOPPING CART---")
        if len(cart)== 0:
            print("your cart is currently empty.")
        else:
            for item in cart:
                print(f"-{item}")
                print(f"total items in cart: {len(cart)}")
                #optional: clear cart after check out
                cart.clear()
                print("checkout complete! Thank you for shopping with us!")
    elif choise == "5":
        print("\n Exiting store. Thank you for visiting!")
        store_is_open = False
    else:
        print("\n Invalid choice, please pick numbers 1 to 5.")

        