# SERVER_NAMES OF SERVERS
Server_names = ["shadow relm", "ebon citadel", "abyssal-core-03", "ashen-vault-04", "obsidian-gate-05", "void-sentinel-06", "phantom-node-07", "dread-keep-08"]
is_running = True
while is_running == True:
    print("=== SERVER MANAGEMENT MENU ===")
    print("1. Check Servers Status")
    print("2. Restart Server")
    print("3. Stop Server")
    print("4. Exit")
    choice = input("enter option(1-4):")
    if choice == "1":
        print(Server_names)
    elif choice == "2":
        print("Restart_Server")
    elif choice == "3":
        print("Stop_Server")
    elif choice =="4":
        print("exiting system... Goodbye!")
        is_running = False
    else:
        print("invalid option . please pick number from 1 to 4.")
        
        


