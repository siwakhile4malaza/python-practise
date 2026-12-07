rules = ["allow-ssh", "allow-http", "allow-https", "deny-all-imbound", "allow-dns"]
web_rules=rules[0:3]
print("web traffic rules:", web_rules)
critical_rules =rules[-2:]
print("critical security rules:", critical_rules)
backup_rules=rules[:]
print("backup copy created", backup_rules)