import socket
import threading

# Server config
HOST = "0.0.0.0"  # Listen on all interfaces
PORT = 12345

# Create TCP socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))
server_socket.listen(5)

print(f"[START] Multi-threaded TCP Server running on {HOST}:{PORT}")

# Handle a single client connection
def handle_client(client_socket, address):
    print(f"[NEW CONNECTION] {address} connected.")
    client_socket.sendall("Welcome to the server!\n".encode())

    while True:
        try:
            message = client_socket.recv(1024).decode().strip()
            if not message:
                break
            print(f"[FROM {address}] {message}")

            if message.lower() == "/quit":
                print(f"[INFO] {address} disconnected.")
                break

            # Echo message back to client
            client_socket.sendall(f"Server received: {message}\n".encode())

        except ConnectionResetError:
            print(f"[ERROR] {address} connection lost unexpectedly.")
            break

    client_socket.close()

# Accept new clients
while True:
    client_socket, address = server_socket.accept()
    client_thread = threading.Thread(target=handle_client, args=(client_socket, address))
    client_thread.start()
