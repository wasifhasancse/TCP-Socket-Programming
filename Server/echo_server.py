import socket

HOST = '127.0.0.1'  # Localhost
PORT = 65438        # Port number

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
    server_socket.bind((HOST, PORT))
    server_socket.listen()
    print(f"Echo server listening on {HOST}:{PORT}...")

    conn, addr = server_socket.accept()
    with conn:
        print(f"Connected by {addr}")
        while True:
            data = conn.recv(1024)  # Receive up to 1024 bytes
            if not data:
                break  # Client closed connection
            print("Received:", data.decode())
            conn.sendall(data)  # Echo the data back
