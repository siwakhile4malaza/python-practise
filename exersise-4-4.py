standard_ports=(22, 80, 444)
print(F"SHH Port:{standard_ports[0]}")
print(F"HTTPS Port:{standard_ports[2]}")
print("allowed system ports:")
for port in standard_ports:
    print(f"port number:{port}")
    