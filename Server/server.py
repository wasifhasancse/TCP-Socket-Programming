import socket
from datetime import datetime

HOST = '127.0.0.1'  # Localhost
PORT = 65432        # Port to listen on (non-privileged ports > 1023)

# Create TCP socket
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
    server_socket.bind((HOST, PORT))
    server_socket.listen()

    print(f"Server listening on {HOST}:{PORT}...")
    while True:
        conn, addr = server_socket.accept()
        with conn:
            print(f"Connected by {addr}")
            # Get current date and time
            now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            conn.sendall(now.encode())
