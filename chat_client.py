import socket

# ---------------- Step 1: Connect to Server ----------------
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
try:
    client_socket.connect(("localhost", 12345))
    print("Connected to server!")
except ConnectionRefusedError:
    print("Could not connect to server. Make sure the server is running.")
    client_socket.close()



# ---------------- Step 2: Chat Loop ----------------
while True:
    msg = input("Client: ")
    client_socket.send(msg.encode())
    if msg.lower() == "bye":
        break
    data = client_socket.recv(1024).decode()
    print("Server:", data)
    if data.lower() == "bye":
        break

client_socket.close()