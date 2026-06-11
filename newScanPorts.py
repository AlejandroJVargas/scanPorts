import socket  # We import library to handle better the connections of network

# 1.- We ask the user to put their IP that want to audit


ip_objective = input("Please insert the IP to scan (ex.: 127.0.0.1): ")
ports = [
    21,
    22,
    23,
    25,
    80,
    443,
    3389,
    8080,
]  # We will use a lists of ports (the most commons and secure in cibersecurity)

print(f"\nStarting scanning on {ip_objective}")
print("-" * 50)

# for it going to take a port from the list one by one

for port in ports:
    # 2.- We create the object of connection (Socket)
    # AF_INET means IPv4 and SOCK_STREAM means that use protocol TCP
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    # We put time limit of 1 second so it dont freeze when waiting
    client.settimeout(1.0)

    # 3.- We try to connect 'connect_ex' return a number: 0 if connects or an error if fails
    result = client.connect_ex((ip_objective, port))

    # We analyze the result in the specific port
    if result == 0:
        print(f"[+] Port {port:<5} : OPEN")
    else:
        # If you want to see all the closed port, leave this line
        # If you want to see the open ones, you can erase it or comment
        print(f"[-] Port {port:<5} : Closed")

    # Is VITAL to close the socket in the end of every bucle
    client.close()

print("-" * 50)
print("The scan finished with success.")
