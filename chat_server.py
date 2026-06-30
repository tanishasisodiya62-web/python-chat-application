# import socket

# # ---------------- Step 1: Setup Server ----------------
# server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# try:
#     server_socket.bind(("localhost", 12345))  # host & port
# except OSError:
#     print("Could not bind to port 12345.")
#     server_socket.close()
# server_socket.listen(1)
# print(" Server started, waiting for connection...")

# conn, addr = server_socket.accept()
# print(f" Connected to {addr}")

# # ---------------- Step 2: Chat Loop ----------------
# # while True:
# #     try:
# #         data = conn.recv(1024).decode()
# #         if not data or data.lower() == "bye":
# #          print("Client disconnected.")
# #         break
# #     print("Client:", data)
# #     msg = input("Server: ")
    
# #     if msg.lower() == "bye":
# #         break
# #     conn.send(msg.encode())




# while True:
#     try:
#         data = conn.recv(1024).decode()

#         if not data:
#             print("Client disconnected.")
#             break

#         if data.lower() == "bye":
#             print("Client sent bye. Closing connection.")
#             break

#         print("Client:", data)

#         msg = input("Server: ")

#         conn.send(msg.encode())

#         if msg.lower() == "bye":
#             break

#     except Exception as e:
#         print("Connection error:", e)
#         break




# conn.close()
# server_socket.close()







import socket

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    server_socket.bind(("localhost", 12345))
    server_socket.listen(1)
    print("Server started, waiting for connection...")

    conn, addr = server_socket.accept()
    print("Connected to", addr)

    while True:
        try:
            data = conn.recv(1024).decode()

            if not data:
                print("Client disconnected.")
                break

            if data.lower() == "bye":
                print("Client sent bye. Closing connection.")
                break

            print("Client:", data)

            msg = input("Server: ")

            # server reply ONLY if client is connected
            conn.send(msg.encode())

            if msg.lower() == "bye":
                break

        except Exception as e:
            print("Connection error:", e)
            break

except Exception as e:
    print("Server error:", e)

finally:
    try:
        conn.close()
    except:
        pass
    server_socket.close()
    print("Server closed.")