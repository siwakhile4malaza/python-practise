server ={"hostname":"web-prod-01",
         "ip_adress":"192.168.1.50",
         "status":"active",
         "cpu cores":4}
print(f"Server Name: {server['hostname']}")
print(f"Ip Adress:{server['ip_adress']}")
server["Environment"]= "production"
server["status"]="maintenance"
print(f"Upadated Status:{server['status']}")
print(f"full Record:{server}")