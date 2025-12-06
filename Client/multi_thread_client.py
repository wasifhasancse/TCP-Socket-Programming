import socket

# Server config
SERVER_HOST = "127.0.0.1"  # Change to server IP if needed
SERVER_PORT = 12345

# Create TCP socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((SERVER_HOST, SERVER_PORT))

# Receive welcome message
print(client_socket.recv(1024).decode(), end="")

print("[INFO] Type /quit to exit.")

while True:
    message = input("You: ")
    client_socket.sendall(message.encode())

    if message.lower() == "/quit":
        break

    data = client_socket.recv(1024).decode()
    print(data, end="")

client_socket.close()
