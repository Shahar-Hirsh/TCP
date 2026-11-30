import subprocess
from scapy.all import *

def is_ip_valid(ip_address):
    """
    checks if the ip is valid
    :param ip_address: the ip to check
    :type ip_address: str
    :return: if the ip is valid
    :rtype: bool
    """

    valid = True
    list_ip = ip_address.split('.')
    if len(list_ip) == 4:
        for i in list_ip:
            if not i.isdigit() or not int(i) <= 255:
                valid = False
                break
    else:
        valid = False

    return valid

def is_ip_active(ip_address):
    """
    checks if the ip is active
    :param ip_address: the ip to check
    :type ip_address: str
    :return: if the ip is active
    :rtype: bool
    """
    command = ["ping", "-w", "1000", ip_address]  # Build the ping command, 1000ms timeout

    # Execute the ping command and suppress standard output and errors
    # stdout=subprocess.DEVNULL - Discard standard output so nothing prints to the console
    # stderr=subprocess.DEVNULL - Discard error messages so errors don't clutter the console
    result = subprocess.run(command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    return result.returncode == 0 # 0 means the host replied successfully

while True:
    ip = input("enter ip - ")
    if not is_ip_valid(ip):
        print("invalid ip - try again")
    elif not is_ip_active(ip):
        print("ip address is not active - try again")
    else:
        break

#192.168.5.172
for port in range(5040,5042):
    p =  IP(dst=ip) / TCP(dport=port, flags="S")
    ans = sr1(p, timeout=2, verbose=0)
    if ans and TCP in ans and ans[TCP].flags.S and ans[TCP].flags.A:
        print(port, "is open")

print("You've reached the end")
