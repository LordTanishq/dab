import threading
import time


class Replica:
    def __init__(self, rid):
        self.rid, self.store = rid, {}
    def write(self, key, value): self.store[key] = value
    def read(self, key): return self.store.get(key, None)


class ReplicationSystem:
    def __init__(self, num_replicas=3):
        self.replicas = [Replica(i) for i in range(num_replicas)]

    def strong_update(self, key, value):
        for r in self.replicas: r.write(key, value)

    def eventual_update(self, primary_idx, key, value):
        self.replicas[primary_idx].write(key, value)


if __name__ == "__main__":
    sys = ReplicationSystem(3)
    sys.strong_update("x", "100")
    sys.eventual_update(0, "x", "200")
