
"""
    python client.py 127.0.0.1 12345
"""
import socket
import threading

SERVER = "127.0.0.1"  # Change to server IP if needed
PORT = 12345

def receive(sock):
    while True:
        try:
            data = sock.recv(1024).decode()
            if not data:
                break
            print(data)
        except:
            break

def main():
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect((SERVER, PORT))

    threading.Thread(target=receive, args=(sock,), daemon=True).start()

    while True:
        msg = input()
        if msg.lower() == "/quit":
            sock.close()
            break
        sock.sendall(msg.encode())

if __name__ == "__main__":
    main()
