cpu_loads =[15, 65, 95, 25, 38, 50, 70, 44]
for load in cpu_loads:
    if load >85:
        print(f"CRITICAL: CPU is {load}%! Scaling up resources...")
    elif load >50:
        print(f"WARNING: CPU Is Elevated at{load}%! Monitoring closley...")
    else:
        print(f"NORMAL:CPU is healthy at {load}%!")
        
