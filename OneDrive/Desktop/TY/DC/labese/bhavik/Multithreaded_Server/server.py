import socket
import threading


def handle_client(conn):
    conn.sendall(b"Hello\n")
    conn.close()


def start_server():
    server = socket.socket()
    server.bind(("0.0.0.0", 9000))
    server.listen(5)
    print("[SERVER] Listening on 0.0.0.0:9000")
    while True:
        conn, _ = server.accept()
        threading.Thread(target=handle_client, args=(conn,), daemon=True).start()


if __name__ == "__main__":
    start_server()
