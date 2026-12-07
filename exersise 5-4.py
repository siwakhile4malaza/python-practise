user_role ="admin"
mfa_enabled = True
if user_role == "admin" and mfa_enabled == True:
    print("full administrative access granetd.")
else:
    print("access restricted:MFA required for admins.")
server_status = "maintenance"
if server_status =="offline" or server_status =="maintenance":
    print("server unavaliable for public traffic.")
else:
    print("server online and accepting traffic.")
    

        