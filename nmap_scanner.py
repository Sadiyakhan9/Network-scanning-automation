import os

target = input("Enter IP or hostname: ")
os.system("nmap " + target)
