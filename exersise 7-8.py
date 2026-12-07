# Cloud Port & Resource Manager (buggy version)

active_ports = [8080, 444, 22]

print("=== Cloud Port & Resource Manager ===")

while True:
    print("\nOptions:")
    print("1. View active ports")
    print("2. Add port")
    print("3. Remove port")
    print("4. Check port status")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        for p in active_ports:
            print("Port:", p)

    elif choice == "2":
        new_port = int(input("Enter new port number: "))
        if new_port not in active_ports:
            active_ports.append(new_port)
            print("Port added:", new_port)
        else:
            print("Port already exists!")

    elif choice == "3":
        remove_port = input("Enter port number to remove: ")
        if int(remove_port) in active_ports:
            active_ports.remove(int(remove_port))
            print("Port removed:", remove_port)
        else:
            print("Port not found!")

    elif choice == "4":
        check_port = input("Enter port number to check: ")
        if check_port in active_ports:
            print("Port", check_port, "is ACTIVE")
        elif check_port not in active_ports:
            print("Port", check_port, "is CLOSED")
        else:
            print("Unexpected error occured")

    elif choice == "5":
        print("Shutting down manager...")
        break

    else:
        print("Invalid choice, try agan.")
