#system port checker using a flag variable and 'continue'
active = True
blocked_ports= [88, 444, 888]

while active:
    port_input = input("enter port number sscan (or '0' to exist ):")
    port = int(port_input) # convert text input to an integer

    if port == 0:
       active = False # flag variable flips conditions to exist naturally
       print("stopping port scanneer...")
       continue # jumps straight to the top (where active is now false)

    if port in blocked_ports:
      print(f"port{port}is BLOCKED by firewall settings. skipping scan...")
      continue # skips the rest of the loop for this blocked port

    print(f"port{port} is open and reachable.")