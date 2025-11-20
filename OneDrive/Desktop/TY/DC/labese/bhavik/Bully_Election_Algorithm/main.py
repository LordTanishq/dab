class Node:
    def __init__(self, node_id):
        self.id, self.alive = node_id, True

class BullySystem:
    def __init__(self, node_ids):
        self.nodes = {nid: Node(nid) for nid in node_ids}
        self.coordinator = max(node_ids)

    def fail_node(self, nid):
        self.nodes[nid].alive = False
        if nid == self.coordinator:
            self.coordinator = max((n.id for n in self.nodes.values() if n.alive), default=None)

    def start_election(self, starter_id):
        higher_nodes = [n for n in self.nodes.values() if n.id > starter_id and n.alive]
        self.coordinator = starter_id if not higher_nodes else max(n.id for n in higher_nodes)

if __name__ == "__main__":
    system = BullySystem([1, 2, 3, 4, 5])
    system.fail_node(5)
    system.start_election(2)
    print("Coordinator:", system.coordinator)
