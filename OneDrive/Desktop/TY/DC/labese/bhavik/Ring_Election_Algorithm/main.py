class Process:
    def __init__(self, pid):
        self.id = pid
        self.alive = True

class RingElectionSystem:
    def __init__(self, process_ids):
        self.processes = [Process(pid) for pid in process_ids]
        self.n = len(self.processes)
        self.coordinator = max(process_ids)

    def get_next_alive(self, index):
        i = (index + 1) % self.n
        while not self.processes[i].alive:
            i = (i + 1) % self.n
        return i

    def start_election(self, starter_id):
        idx = next(i for i, p in enumerate(self.processes) if p.id == starter_id)
        election_msg = [starter_id]
        current = idx
        while True:
            next_i = self.get_next_alive(current)
            next_pid = self.processes[next_i].id
            if next_pid in election_msg:
                break
            election_msg.append(next_pid)
            current = next_i
        self.coordinator = max(election_msg)

# Example Simulation
if __name__ == "__main__":
    system = RingElectionSystem([1, 2, 3, 4, 5])
    system.start_election(2)
