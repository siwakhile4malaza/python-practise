NAMES=["ALICE","BOB","CHARLIE"]
print(F"HELLO {NAMES[0]} HOPE YOU ARE HAVING A GREAT DAY !")
print(F"HELLO {NAMES[1]} HOPE YOU ARE HAVING A GREAT DAY !")
print(F"HELLO {NAMES[2]} HOPE YOU ARE HAVING A GREAT DAY !")


AWS_SERVICES=["S3", "EC2", "LAMBDA"]
print(F"CLOUD SERVICE 1 {AWS_SERVICES[0].upper()}")
print(F"CLOUD SERVICE 2 {AWS_SERVICES[1].upper()}")
print(F"CLOUD SERVICE 3 {AWS_SERVICES[2].upper()}")

azure_services=[ "VIRTUAL MACHINES", "BLOB STORAGE", "AZURE SQL"    ]
azure_services[2]= "cosmos db"
azure_services.append("entra id")
azure_services.remove("VIRTUAL MACHINES")

print("updated azure services:")
print(azure_services)

