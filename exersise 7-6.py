# System Administration Menu (buggy version)

users = ["admin", "guest", "testuser"]

print("=== System Administration Menu ===")

while True:
    print("\nOptions:")
    print("1. View users")
    print("2. Add user")
    print("3. Remove user")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        for u in users:
            print("User:", u)

    elif choice == "2":
        new_user = input("Enter new username: ")
        users.append=(new_user)
        print("User added:", new_user)

    elif choice == "3":
        remove_user = input("Enter username to remove: ")
        if remove_user in users:
            users.remove(remove_user)
            print("User removed:", remove_user)
        else:
            print("User not found!")

    elif choice == "4":
        print("Exiting system...")
        break

    else:
        print("Invalid choice, try again.")
