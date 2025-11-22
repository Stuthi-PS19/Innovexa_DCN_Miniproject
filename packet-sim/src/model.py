class Packet:
    def __init__(self, src, dest, payload="", ttl=16):
        self.src = src
        self.dest = dest
        self.payload = payload
        self.ttl = ttl

    def __repr__(self):
        return f"Packet({self.src}->{self.dest}, ttl={self.ttl})"


class Link:
    def __init__(self, a, b, cost=1, delay=1.0):
        self.a = a
        self.b = b
        self.cost = cost
        self.delay = delay
        self.active = True  # For link failure

    def other(self, node_id):
        if node_id == self.a:
            return self.b
        elif node_id == self.b:
            return self.a
        return None


class Router:
    def __init__(self, router_id):
        self.id = router_id
        self.neighbours = {}        # {router_id: cost}
        self.routing_table = {}     # {dest: next_hop}

    def add_neighbour(self, neighbour_id, cost):
        self.neighbours[neighbour_id] = cost

    def set_next_hop(self, dest, next_hop):
        self.routing_table[dest] = next_hop

    def get_next_hop(self, dest):
        return self.routing_table.get(dest, None)

    def __repr__(self):
        return f"Router({self.id})"
