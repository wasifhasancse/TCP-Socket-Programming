import socket

# Server configuration
SERVER_HOST = "127.0.0.1"  # Change to server IP if on different machine
SERVER_PORT = 12345

# Create UDP socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

print("[INFO] UDP Chat Client started. Type /quit to exit.")

while True:
    # Get user input
    message = input("You: ")
    client_socket.sendto(message.encode(), (SERVER_HOST, SERVER_PORT))

    if message.lower() == "/quit":
        print("[INFO] Disconnected from server.")
        break

    # Receive server's reply
    data, _ = client_socket.recvfrom(1024)
    print(f"Server: {data.decode().strip()}")

client_socket.close()
