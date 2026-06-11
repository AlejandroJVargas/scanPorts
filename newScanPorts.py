import socket  # We import library to handle better the connections of network

# 1.- We ask the user to put their IP that want to audit


ip_objective = input("Please insert the IP to scan (ex.: 127.0.0.1): ")
port = 443  # We will use first the port HTTPS

print(f"\nTrying connection to {ip_objective} in the port {port}")

# 2.- We create the object of connection (Socket)
# AF_INET means IPv4 and SOCK_STREAM means that use protocol TCP

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# We put time limit of 2 seconds so it dont freeze when waiting

client.settimeout(2.0)

# 3.- We try to connect 'connect_ex' return a number: 0 if connects or an error if fails

result = client.connect_ex((ip_objective, port))

if result == 0:
    print(f"Alert! The port its open.")
else:
    print(f"The port {port} it's closed or filtered (Code of error: {result})")

# 4.- We closed connection to clean the memory

client.close()
