import socket


def main():
    s = socket.socket()
    s.connect(("localhost", 9000))
    s.sendall(b"Hello\n")
    print(s.recv(1024).decode())
    s.close()


if __name__ == "__main__":
    main()
