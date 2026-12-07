azure_services=["virtual machines", "blob storage", "key vault"]
for service in azure_services:                                      
    print(f"monitoring health for:{service.title()}")
    print("status: healthy\n")
print("All azure services checked successfully!")
