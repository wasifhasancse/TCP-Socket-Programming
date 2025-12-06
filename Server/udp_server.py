import socket

# Server configuration
HOST = "0.0.0.0"  # Listen on all interfaces
PORT = 12345      # Port to listen on

# Create UDP socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_socket.bind((HOST, PORT))

print(f"[START] UDP Chat Server listening on {HOST}:{PORT}")

while True:
    # Receive message from a client
    data, addr = server_socket.recvfrom(1024)  # (message, (ip, port))
    message = data.decode().strip()
    print(f"[FROM {addr}] {message}")

    # If client sends '/quit', stop
    if message.lower() == "/quit":
        print(f"[INFO] Client {addr} disconnected")
        continue

    # Get server reply
    reply = input("Server: ")
    server_socket.sendto(reply.encode(), addr)
