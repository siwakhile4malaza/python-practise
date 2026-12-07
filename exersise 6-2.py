env_ports={"web": 80,
           "secure_web": 444,
           "ssh": 22,
           "database": 5432}
for service,port in env_ports.items():
    print(f"service{service} runs on port{port}")