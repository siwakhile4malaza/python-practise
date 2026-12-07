server_names = ["web01", "web02", "web03", "web04", "web05"]
server_is_running = True
while server_is_running == True:
    print("---Server Options Menu---")
    print(f"total activeservers:{len(server_names)}")
    print("1. View server list")
    print("2. Restart server")
    print("3. Stop server")
    print("4. Add server")
    print("5. Remove server")
    print("6. Search for a server")
    print("7. Exit")
    choice = input("choose a number to acess the server options and learn more:")
    if choice =="1":
        for server in server_names:
            print(f"-{server_name}")
    elif choice == "2":
        print("restarting server...")
    elif choice == "3":
        print("stopping server...")
    elif choice == "4":
        new_seerver=input("enter new server:")
        server_names.append(new_seerver)
        print("server added successfuly")
    elif choice == "5":
        server_name=input("enter server name:")
        server_name.remove(server_name)
        print("server has been successfully been removed")
    elif choice == "6":
        search_name = input("enter server name to search:")
        if search_name in server_names:
            print("server found!")
        else:
            print("server not found")
    elif choice == "7":
        print("exiting server goodbye!")
        server_is_running = False
    else:
        print("invalid option. please pick 1-7")


        


