import os
import socket
import subprocess
import time
import ipaddress

# This function defines what is ping by using subprocess.run to ping any IP that you want. you can define later in the code your ip address
def ping(ip):
    result = subprocess.run(
    ["ping", "-n", "1", ip],
    capture_output=True,
    text=True
    )
    return result
# user input/interface
print("Give the three first parts of IP for example: 192.168.10.X leave the end empty")

ip = input("Give the IP like above said: ")

print("Give the ip address range from 1-255 to ping if those devices are in network: ")

x = int(input("Give the range(beginning): "))
y = int(input("Give the range(end): "))

# Here runs the loop for the pinging process
for i in range (x, y):
    ipv4 = f"{ip}.{i}"
    result = ipv4
    print(ping(result))
    

print("Pinging has ended!")

