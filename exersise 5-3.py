authorised_admins=["alice", "bob", "charlie"]
login_attempt="eve"
if login_attempt in authorised_admins:
    print(f"Access GRANTED for{login_attempt}.")
else:
    print(f"Access DENIED for{login_attempt}")
active_alerts =[]
if active_alerts:
     print("security alerts found!")
else:
     print("No active alerts. All systems operational.")