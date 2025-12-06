import socket

HOST = '127.0.0.1'  # Server's hostname or IP address
PORT = 65432        # The port used by the server

# Create TCP socket
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
    client_socket.connect((HOST, PORT))
    data = client_socket.recv(1024)  # Buffer size 1024 bytes

print("Current date and time from server:", data.decode())
