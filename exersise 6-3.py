cloud_infrastructure= {
"web_server":{
"ip": "10.0.0.1",
"status": "active"
},
"db_server": {
"ip": "10.0.0.2",
"status": "maintance"
    }
}
print(f"web IP: {cloud_infrastructure['web_server'] ['ip']}")
print(f"DB Status: {cloud_infrastructure ['db_server']['status']}")
for server_name, details in cloud_infrastructure.items():
    print(f"server:{server_name} | IP: {details['ip']} | Status: {details['status']}")
