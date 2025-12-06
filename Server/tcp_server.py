import socket
import threading

HOST = "0.0.0.0"
PORT = 12345
clients = {}  # conn -> username

def handle_client(conn, addr):
    try:
        # Get username
        conn.sendall(b"Enter your username: ")
        username = conn.recv(1024).decode().strip()
        if not username:
            conn.close()
            return

        clients[conn] = username
        print(f"[JOIN] {username} from {addr}")
        broadcast(f"*** {username} joined the chat ***", None)

        while True:
            msg = conn.recv(1024).decode()
            if not msg:
                break
            if msg.strip().lower() == "/quit":
                break
            broadcast(f"{username}: {msg}", conn)
    except:
        pass
    finally:
        # Cleanup
        if conn in clients:
            print(f"[LEAVE] {clients[conn]} from {addr}")
            broadcast(f"*** {clients[conn]} left the chat ***", None)
            del clients[conn]
        conn.close()

def broadcast(message, sender_conn):
    for client in list(clients.keys()):
        if client != sender_conn:
            try:
                client.sendall(message.encode())
            except:
                pass

def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen()
    print(f"[LISTENING] Server running on {HOST}:{PORT}")

    while True:
        conn, addr = server.accept()
        threading.Thread(target=handle_client, args=(conn, addr), daemon=True).start()

if __name__ == "__main__":
    main()
