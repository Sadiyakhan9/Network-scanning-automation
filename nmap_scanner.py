import subprocess

print("=== Nmap Scanner ===")

target = input("Enter target IP or hostname: ")

print("1. Host Discovery")
print("2. Port Scan")
print("3. Service Detection")

choice = input("Enter choice: ")

if choice == "1":
    command = ["nmap", "-sn", target]
elif choice == "2":
    command = ["nmap", target]
elif choice == "3":
    command = ["nmap", "-sV", target]
else:
    print("Invalid choice")
    exit()

result = subprocess.run(command, stdout=subprocess.PIPE, text=True)

print("\nResult:\n")
print(result.stdout)
