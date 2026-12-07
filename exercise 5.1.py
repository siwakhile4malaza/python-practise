open_ports= [22, 80, 444]
for port in open_ports:
    if port == 80:
        print(f"WARNING: port {port} is insecure HTTP closing port...")
    else:
        print(f"port {port} is secure.")