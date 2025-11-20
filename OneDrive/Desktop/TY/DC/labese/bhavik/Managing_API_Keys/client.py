import socket


def main():
    s = socket.socket()
    s.connect(("127.0.0.1", 5000))
    s.sendall(b"CREATE\n")
    print(s.recv(1024).decode())
    s.close()


if __name__ == "__main__":
    main()
