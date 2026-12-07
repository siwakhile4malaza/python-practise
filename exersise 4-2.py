storage_sizes = [ 10, 20, 30, 40, 50]
for count in range(1, 4):
    print(f"provioning virtual machine #{count}...")
print("___")
print(f"smallest disk size:{min(storage_sizes)}GB")
print(f"largest disk size:{max(storage_sizes)}GB")
print(f"total storage needed:{sum(storage_sizes)}GB")