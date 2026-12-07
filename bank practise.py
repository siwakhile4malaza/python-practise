Account_holder = "Lindiwe Ruth  Gamedze"
balance = 50000
history = ["initial account opening: R50000"]
session_active = True
while session_active == True:
    print("\n===ATM / MOBILE BANKING CONSOLE ===")
    print(f"welcome, {Account_holder}")
    print("1. check balance")
    print("2. deposit money")
    print("3. withdraw money")
    print("4. view statement")
    print("5. exit")
    choice = input("select an options 1-5: ")
    if choice == "1":
        print(f"\n Your current balance is : R{balance}")
    elif choice == "2":
        deposit_ammount = float(input("enter deposit ammount: R"))
        balance = balance + deposit_ammount
        history.append(f"deposited: R{deposit_ammount}")
        print(f"successfully deposited R{deposit_ammount}")
    elif choice == "3":
        withdraw_ammount = float(input("enter withdrawal ammount: R"))
        if withdraw_ammount <= balance:
            balance = balance - withdraw_ammount
            history.append(f"withdrew: R{withdraw_ammount}")
            print(f"Successfully withdrew R{withdraw_ammount}")
        else:
            print("Insufficient funds! Transaction canceled.")
    elif choice == "4":
        print("/n---Transaction History---")
        for item in history:
            print(f"- {item}")
    elif choice == "5":
        print("\n Thank you for usuing our banking services. Goodbye !")
        session_active = False
    else:
        print("\n Invalid option! please pick number from 1 to 5.")