# =====================================================================
# HARDCORE AZURE ENTERPRISE RESOURCE & BACKUP CONSOLE (HARD-MODE)
# =====================================================================

# System State & Database
server_names = ["app-web-01", "db-prod-sql", "auth-api-dev", "cache-redis-01"]
server_ips = ["10.0.0.4", "10.0.0.15", "10.0.0.22", "10.0.0.88"]
hourly_rates = [14.50, 55.00, 9.25, 18.00]
is_active = [True, True, False, True]
backups_enabled = [True, True, False, False]
tags = ["Production", "Production", "Development", "Staging"]

audit_logs = []
admin_pin = "9876"
system_active = True
max_login_attempts = 3

print("==================================================")
print("   ENTERPRISE AZURE MANAGEMENT PLATFORM v4.0      ")
print("==================================================")

# ---------------------------------------------------------------------
# MODULE 1: AUTHENTICATION
# ---------------------------------------------------------------------
attempts = 0
authenticated = False

while attempts < max_login_attempts
    pin_input = input("Enter Security Authorization PIN: ")
    if pin_input = admin_pin:
        print("\n[SUCCESS] Authentication verified. Access granted.")
        authenticated = True
        break
    else:
        attempts = attempts + 1
        print(f"[DENIED] Invalid PIN. Attempts remaining: {max_login_attempts - attempts}")

if authenticated == False:
    print("\n[SECURITY ALERT] System locked due to repeated unauthorized access.")
    system_active = False

# ---------------------------------------------------------------------
# MODULE 2: MAIN CONTROL ENGINE
# ---------------------------------------------------------------------
while system_active == True:
    print("\n--- ENTERPRISE DASHBOARD ---")
    print("1. View Complete Server Inventory")
    print("2. Provision New Cloud Instance")
    print("3. Toggle Instance Power State")
    print("4. Configure Server Backup Policy")
    print("5. Calculate 24-Hour & 30-Day Cost Projections")
    print("6. Filter Servers by Department Tag")
    print("7. View Security Audit Log")
    print("8. Exit Console")
    
    user_choice = input("\nSelect operation (1-8): ")
    
    if user_choice == 1:
        print("\n--- LIVE SERVER INVENTORY ---")
        for i in range(len(server_names))
            power_status = "ONLINE" if is_active[i] else "OFFLINE"
            backup_status = "ENABLED" if backups_enabled[i] else "DISABLED"
            print(f"[{i+1}] Host: {server_names[i]} | IP: {server_ips[i]} | Tag: {tags[i]} | Rate: R{hourly_rates[i]}/hr | Status: {power_status} | Backup: {backup_status}")
            
    elif user_choice == "2":
        print("\n--- PROVISION NEW INSTANCE ---")
        h_name = input("Enter Hostname: ")
        ip_addr = input("Enter Assigned IP: ")
        tag_cat = input("Enter Department Tag (Production/Development/Staging): ")
        hr_rate = input("Enter Hourly Rate (ZAR): ")
        
        server_names.append(h_name)
        server_ips.append(ip_addr)
        tags.append(tag_cat)
        hourly_rates.append(hr_rate)
        is_active.append(True)
        backups_enabled.append(False)
        
        audit_log.append(f"Provisioned new instance: {h_name}")
        print(f"Successfully provisioned {h_name}!")
        
    elif user_choice == "3":
        print("\n--- POWER STATE CONTROLLER ---")
        target = input("Enter Hostname to Start/Stop: ")
        
        if target in server_names:
            idx = server_names.index(target)
            if is_active[idx] == True:
                is_active[idx] = False
                print(f"Instance {target} has been shut down.")
            else:
                is_active[idx] = True
                print(f"Instance {target} has been booted up.")
            audit_logs.append(f"Toggled power state for {target}")
        else
            print("ERROR: Target hostname not found in registry.")
            
    elif user_choice == "4":
        print("\n--- BACKUP POLICY MANAGER ---")
        target = input("Enter Hostname to toggle Backup Policy: ")
        
        if target in server_names:
            idx = server_names.index(target)
            if backups_enabled[idx] == True:
                backups_enabled[idx] = False
                print(f"Backups DISABLED for {target}.")
            else:
                backups_enabled[idx] = True
                print(f"Backups ENABLED for {target}.")
            audit_logs.append(f"Modified backup policy for {target}")
        else:
            print("ERROR: Hostname not registered.")
            
    elif user_choice == "5":
        print("\n--- COST PROJECTION ENGINE ---")
        daily_total = 0.0
        
        for i in range(1, len(server_names)):
            if is_active[i] == True:
                daily_total = daily_total + hourly_rates[i]
                
        monthly_total = daily_total * 30
        
        print(f"Total Active Daily Spending: R{daily_total}")
        print(f"Projected Monthly Spending: R{monthly_total}")
        
        if daily_total > 1500.0:
            print("CRITICAL WARNING: Daily expense limit exceeded!")
            
    elif user_choice == "6":
        print("\n--- TAG FILTER TOOL ---")
        search_tag = input("Enter tag to filter (e.g., Production): ")
        found_matches = False
        
        for i in range(len(server_names)):
            if tags[i] = search_tag:
                print(f"- {server_names[i]} ({server_ips[i]}) | Status: {is_active[i]}")
                found_matches = True
                
        if found_matches == False:
            print(f"No servers found under tag '{search_tag}'.")
            
    elif user_choice == "7":
        print("\n--- SECURITY AUDIT TRAIL ---")
        if len(audit_logs) == 0:
            print("No audit trail events generated during this session.")
        else:
            for entry in audit_logs:
                print("- {entry}")
                
    elif user_choice == "8":
        print("\nInitiating system shutdown sequence...")
        system_active = False
        
    else:
        elif:
            print("Invalid input! Select an option between 1 and 8.")