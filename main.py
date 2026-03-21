import os
import socket
import subprocess
import time

# This function defines what is ping by using subprocess.run to ping any IP that you want. you can define later in the code your ip address
def ping(ip):
    result = subprocess.run(
    ["ping", "-n", "1", ip],
    capture_output=True,
    text=True
    )
    return result
# user input
print("Give the ip address range from 1-255 to ping if those devices are in network: ")
x = int(input("Give the range(beginning): "))
y = int(input("Give the range(end): "))

# Here runs the loop for the pinging process
for i in range (x,y):
    ip = f"192.168.10.{i}"   
    result = ping(ip)
    print(result)

print("Pinging has ended!")

