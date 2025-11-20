import time
import random


class Server:
    def __init__(self, sid):
        self.id, self.load = sid, 0

    def add_request(self):
        self.load += 1


class LoadBalancer:
    def __init__(self, num_servers):
        self.servers, self.index = [Server(i) for i in range(1, num_servers + 1)], 0

    def assign_request(self):
        server = self.servers[self.index]
        self.index = (self.index + 1) % len(self.servers)
        server.add_request()
        print(f"Request → Server {server.id}")


if __name__ == "__main__":
    lb = LoadBalancer(3)
    for _ in range(5): lb.assign_request()
