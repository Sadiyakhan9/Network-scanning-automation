import os

target = input("Enter IP or hostname: ")
response = os.system("ping -c 1 " + target)

if response == 0:
    print(target, "is up")
else:
    print(target, "is down")
