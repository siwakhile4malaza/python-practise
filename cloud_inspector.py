import platform
print(platform.system())

import subprocess
#define our target host (google's public DNS)
target = "8.8.8.8"

#run a single ping command
result =subprocess.run(["ping", "-n", "1", target])
#print the exit code (0 means success)
print("return code:" , result.returncode)

with open("health.log", "a") as my_file:
    my_file.write("network ping was succesful!\n")
Port platform
import subprocess

os_type = platform.system()
target = "8.8.8.8"

result = subprocess.run(["ping", "-n", "1", target])

if result.returncode = 0:
    status = "SUCCESS"
else:
    status = "FAILED"

with open("health.log", "a") as my_file:
my_file.write(f"OS: {os_type} | Target: {target} | Status: {status_code}\n") 