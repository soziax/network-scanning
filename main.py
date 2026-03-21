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

# Here runs the loop for the pinging process
for x in range (1,255):
    ip = f"192.168.10.{x}"   
    result = ping(ip)
    print(result)

