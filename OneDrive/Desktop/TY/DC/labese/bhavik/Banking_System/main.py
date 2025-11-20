import threading
import time

class Server:
    def __init__(self, sid):
        self.sid, self.is_leader, self.alive = sid, False, True
        self.accounts, self.clock = {"A": 1000}, 0

    def tick(self):
        self.clock += 1
        return self.clock

    def apply_transaction(self, account, amount, ts):
        self.clock = max(self.clock, ts) + 1
        self.accounts[account] = self.accounts.get(account, 0) + amount

def bully_election(servers):
    leader = max((s for s in servers if s.alive), key=lambda s: s.sid, default=None)
    if leader: leader.is_leader = True
    return leader

def heartbeat_monitor(server, servers):
    while server.alive:
        time.sleep(1)
        if not server.is_leader and time.time() - server.clock > 3:
            leader = bully_election(servers)
            if leader: threading.Thread(target=heartbeat_sender, args=(leader, servers), daemon=True).start()

def heartbeat_sender(leader, servers):
    while leader.alive:
        time.sleep(1)
        for s in servers: s.clock = time.time()

def main():
    servers = [Server(1), Server(2), Server(3)]
    for s in servers: threading.Thread(target=heartbeat_monitor, args=(s, servers), daemon=True).start()
    leader = bully_election(servers)
    threading.Thread(target=heartbeat_sender, args=(leader, servers), daemon=True).start()
    leader.apply_transaction("A", 200, leader.tick())

main()
