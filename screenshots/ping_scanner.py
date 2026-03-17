import subprocess
import platform

print("=== Ping Scanner ===")

host = input("Enter hostname or IP address: ")

param = "-n" if platform.system().lower() == "windows" else "-c"

command = ["ping", param, "4", host]

result = subprocess.run(command, stdout=subprocess.PIPE, text=True)

if result.returncode == 0:
    print("\nHost is reachable")
else:
    print("\nHost is not reachable")

print("\nPing Output:\n")
print(result.stdout)

