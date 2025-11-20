class Node:
    def __init__(self, node_id, total_nodes):
        self.node_id = node_id
        self.vector_clock = [0] * total_nodes

    def internal_event(self):
        self.vector_clock[self.node_id] += 1

    def send_message(self, receiver):
        self.vector_clock[self.node_id] += 1
        receiver.receive_message(self.vector_clock)

    def receive_message(self, message_clock):
        self.vector_clock = [
            max(local, received)
            for local, received in zip(self.vector_clock, message_clock)
        ]
        self.vector_clock[self.node_id] += 1


class DistributedSystem:
    def __init__(self, num_nodes):
        self.nodes = [Node(i, num_nodes) for i in range(num_nodes)]

    def simulate(self):
        p0, p1, p2 = self.nodes
        p0.internal_event()
        p0.send_message(p1)
        p1.internal_event()
        p1.send_message(p2)

# Run simulation
system = DistributedSystem(3)
system.simulate()
