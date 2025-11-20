import time
import random


class Server:
    def __init__(self, sid, offset):
        self.sid, self.offset, self.logs = sid, offset, []
    def log(self, message): self.logs.append({"server": self.sid, "msg": message})

class LogManager:
    @staticmethod
    def merge(servers):
        logs = [(s.sid, rec) for s in servers for rec in s.logs]
        return sorted(logs, key=lambda x: x[0])

if __name__ == "__main__":
    servers = [Server(0, 0), Server(1, 0)]
    for s in servers: s.log("event")
    merged = LogManager.merge(servers)
    print(merged)
