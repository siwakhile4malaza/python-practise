# Interactive CLI tool loop
while True:
    command = input("enter command('status', 'restart', or 'quit'):")
    if command == "quit":
         print("existing management console...")
         break #immediately terminates the loop
    elif command == "status":
            print("system status: All service operational.")
    elif command =="restart":
        print("Restarting web services...")
    else:
        print(f"unknown command: '{command}'")        