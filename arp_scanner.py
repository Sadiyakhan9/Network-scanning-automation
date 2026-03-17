import subprocess

print("=== ARP Scanner ===")

try:
    result = subprocess.run(["arp", "-a"], stdout=subprocess.PIPE, text=True)

    print("\nIP Address and MAC Address Table:\n")
    print(result.stdout)

except Exception as e:
    print("Error:", e)

