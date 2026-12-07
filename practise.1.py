#server_names of this server
server_names = ["web 01", "web 02", "web03", "web04", "web05"]
server_is_running = True
while server_is_running == True:
    print("====Serever Options Menu===")
    print(f"total active servers:{len(server_names)}")
    print("1.server names")
    print("2.restart server")
    print("3.stop server")
    print("4.add server")
    print("5.remove server")
    print("6.search for a server")
    print("7.exit server")
    choice = input ("enter option (1-7):")
    if choice == "1":
        print("\n--- Active Server List ---")
        for server in server_names:
            print(f"-{server}")
    elif choice == "2":
        print("restarting_server...")
    elif choice == "3":
        print("stopping server...")
    elif choice == "4":
        new_server = input("input new server name:")
        server_names.append(new_server)
        print("server added successfully!")
    elif choice == "5":
        server_name = input("enter server name to remove:")
        if server_name in server_names:
            server_names.remove(server_name)
            print("server has been successfully removed")
    elif choice == "6":
        search_name = input("enter server name:")
        if search_name in server_names:
            print("server found!")
        else:
            print("server not found!")
    elif choice == "7":
        print("exiting server goodbye!")
        server_is_running = False
    else:
        print("invalid option. please pick 1-7") 
