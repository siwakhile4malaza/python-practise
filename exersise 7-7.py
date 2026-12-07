# Server Status Checker (buggy version)

servers = ["web01", "db01", "cache01"]

print("=== Server Status Checker ===")

while True:
    print("\nOptions:")
    print("1. View servers")
    print("2. Check server status")
    print("3. Add server")
    print("4. Remove server")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        for s in servers:
            print("Server:", s)

    elif choice == "2":
        server_name = input("Enter server name to check: ")
        if server_name in servers:
            print("Status of", server_name, "is: RUNNING")
        elif server_name not in servers:
            print("Server not found!")
        else:
            print("Unexpected error")

    elif choice == "3":
        new_server = input("Enter new server name: ")
        servers.append(new_server)
        print("Server added:", new_server)

    elif choice == "4":
        remove_server = input("Enter server name to remove: ")
        if remove_server in servers:
            servers.remove(remove_server)
            print("Server removed:", remove_server)
        else:
            print("Server not found!")

    elif choice == "5":
        print("Exiting checker...")
        break

    else:
        print("Invalid choice, try again.")
